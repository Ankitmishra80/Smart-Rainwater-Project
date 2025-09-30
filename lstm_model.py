
import pandas as pd
import numpy as np
from sklearn.preprocessing import MinMaxScaler
from tensorflow.keras.models import Sequential, load_model
from tensorflow.keras.layers import LSTM, Dense
import os

# --- Configuration ---
DATA_FILE = 'synthetic_tank_data.csv'
MODEL_FILE = 'lstm_model.h5'
LOOK_BACK = 90
FORECAST_HORIZON = 7
FEATURES = ['Tank_Level', 'Rainfall', 'day_of_year', 'rolling_mean_7_tank', 'rolling_mean_7_rain']
TARGETS = ['Tank_Level', 'Rainfall']

# --- Data Loading and Preprocessing ---
def load_and_preprocess_data(file_path):
    """Loads and preprocesses the synthetic tank data."""
    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Data file not found: {file_path}")

    df = pd.read_csv(file_path, parse_dates=['Date'], index_col='Date')

    # Feature Engineering
    df['day_of_year'] = df.index.dayofyear
    df['rolling_mean_7_tank'] = df['Tank_Level'].rolling(window=7).mean()
    df['rolling_mean_7_rain'] = df['Rainfall'].rolling(window=7).mean()

    # Handle NaNs created by rolling means
    df.fillna(method='bfill', inplace=True)

    return df

# --- Sequence Creation ---
def create_sequences(data, look_back, forecast_horizon):
    """Creates input sequences and corresponding outputs for the LSTM."""
    X, y = [], []
    for i in range(len(data) - look_back - forecast_horizon + 1):
        X.append(data[i:(i + look_back), :])
        y.append(data[(i + look_back):(i + look_back + forecast_horizon), :len(TARGETS)])
    return np.array(X), np.array(y)

# --- Model Definition ---
def define_lstm_model(look_back, n_features, forecast_horizon, n_targets):
    """Defines the multivariate LSTM model."""
    model = Sequential()
    model.add(LSTM(50, activation='relu', input_shape=(look_back, n_features)))
    model.add(Dense(forecast_horizon * n_targets))
    model.compile(optimizer='adam', loss='mse')
    return model

# --- Prediction Function ---
def predict_next_7_days(data, model, scaler_features, scaler_targets):
    """Makes a 7-day forecast on the most recent data."""
    # Ensure data has enough records for a look-back
    if len(data) < LOOK_BACK:
        raise ValueError(f"Insufficient data for a look-back of {LOOK_BACK} days. At least {LOOK_BACK} days are required.")

    # Get the last 'look_back' days
    recent_data = data.tail(LOOK_BACK)
    
    # Scale the features
    scaled_recent_data = scaler_features.transform(recent_data[FEATURES])
    
    # Reshape for the model
    input_data = np.reshape(scaled_recent_data, (1, LOOK_BACK, len(FEATURES)))
    
    # Make prediction
    prediction_scaled = model.predict(input_data)
    
    # Reshape the prediction to be (forecast_horizon, n_targets) for inverse transform
    prediction_reshaped = prediction_scaled.reshape(FORECAST_HORIZON, len(TARGETS))

    # Inverse transform the prediction
    prediction = scaler_targets.inverse_transform(prediction_reshaped)
    
    return prediction

# --- Main Execution Block ---
if __name__ == "__main__":
    # 1. Load and preprocess data
    df = load_and_preprocess_data(DATA_FILE)

    # 2. Scale data
    scaler_features = MinMaxScaler(feature_range=(0, 1))
    scaled_features = scaler_features.fit_transform(df[FEATURES])

    # We need a separate scaler for the target variables to inverse transform the predictions
    scaler_targets = MinMaxScaler(feature_range=(0, 1))
    scaler_targets.fit(df[TARGETS])


    # 3. Create sequences
    X, y = create_sequences(scaled_features, LOOK_BACK, FORECAST_HORIZON)
    
    # Reshape y to be 2D for training (samples, timesteps*features)
    y = y.reshape(y.shape[0], -1)

    # 4. Define and train the model
    if not os.path.exists(MODEL_FILE):
        print("Training new LSTM model...")
        model = define_lstm_model(LOOK_BACK, len(FEATURES), FORECAST_HORIZON, len(TARGETS))
        model.fit(X, y, epochs=50, batch_size=32, verbose=1)
        model.save(MODEL_FILE)
        print(f"Model saved to {MODEL_FILE}")
    else:
        print(f"Loading existing model from {MODEL_FILE}...")
        model = load_model(MODEL_FILE)

    # 5. Make a prediction on the most recent data
    print("\n--- Making 7-Day Forecast ---")
    try:
        forecast = predict_next_7_days(df, model, scaler_features, scaler_targets)
        
        # Create a forecast DataFrame for better readability
        forecast_dates = pd.to_datetime(df.index[-1]) + pd.to_timedelta(np.arange(1, FORECAST_HORIZON + 1), 'D')
        forecast_df = pd.DataFrame(forecast, index=forecast_dates, columns=[f'{col}_forecast' for col in TARGETS])
        
        print("7-Day Forecast:")
        print(forecast_df)

    except ValueError as e:
        print(f"Error during prediction: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
