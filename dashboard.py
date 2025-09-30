import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
from datetime import datetime, timedelta

# Page configuration
st.set_page_config(page_title="Smart Rainwater Management", layout="wide")

# Title
st.title("💧 Smart Rainwater Harvesting Management System")

# Sidebar for controls
st.sidebar.header("System Controls")
tank_capacity = st.sidebar.number_input("Tank Capacity (Liters)", min_value=1000, max_value=20000, value=5000)
current_level = st.sidebar.number_input("Current Tank Level (Liters)", min_value=0, max_value=tank_capacity, value=2500)

# Simulated LSTM Model Class (Replace with your actual trained model)
class SimpleLSTMPredictor:
    def __init__(self):
        pass
    
    def predict(self, input_data):
        # Generate a semi-random but consistent forecast based on input
        # This simulates a real model's predictive behavior
        seed_value = int(abs(sum(input_data.flatten())) % 10000)  # Convert to integer safely
        np.random.seed(seed_value)
        base_forecast = np.array([0, 50, 150, 20, 0, 400, 80])
        noise = np.random.randint(-15, 15, size=len(base_forecast))
        forecast = np.clip(base_forecast + noise, 0, 1000)
        return forecast.reshape(1, -1)

# Simulated Genetic Algorithm Optimizer
class WaterUsageOptimizer:
    def optimize(self, current_level, forecast_rain, tank_capacity):
        recommendations = []
        tank_level = current_level
        
        for i, rain in enumerate(forecast_rain):
            # Simple logic: use more water if rain is forecasted soon
            if rain > 100 and tank_level > tank_capacity * 0.3:
                usage = min(400, tank_level - 500)  # Use more if we have buffer
                advice = "Use for garden irrigation"
            elif tank_level > tank_capacity * 0.8:
                usage = 300  # Prevent overflow
                advice = "Use to prevent overflow"
            else:
                usage = 200  # Conservative usage
                advice = "Normal household use"
            
            # Ensure usage doesn't go below minimum tank level
            usage = max(0, min(usage, tank_level - 200))
            
            # Update tank level based on rain and usage
            inflow = rain * 0.8  # Simulated inflow from rain
            tank_level = min(tank_capacity, max(0, tank_level + inflow - usage))
            
            recommendations.append({
                'day': i + 1,
                'rainfall_forecast': rain,
                'recommended_usage': usage,
                'advice': advice,
                'predicted_tank_level': tank_level
            })
        
        return recommendations

# Load sample data (replace with your actual data loading)
@st.cache_data
def load_sample_data():
    dates = pd.date_range(start='2024-01-01', end='2024-12-31', freq='D')
    rainfall = np.random.randint(0, 100, size=len(dates))
    return pd.DataFrame({'date': dates, 'rainfall_mm': rainfall})

# Main dashboard layout
col1, col2 = st.columns([1, 2])

with col1:
    st.header("📊 Current Status")
    
    # Tank level gauge
    fig = go.Figure(go.Indicator(
        mode = "gauge+number+delta",
        value = current_level,
        domain = {'x': [0, 1], 'y': [0, 1]},
        title = {'text': "Current Tank Level (L)"},
        delta = {'reference': tank_capacity * 0.8, 'increasing': {'color': "RebeccaPurple"}},
        gauge = {
            'axis': {'range': [None, tank_capacity]},
            'bar': {'color': "darkblue"},
            'steps': [
                {'range': [0, tank_capacity*0.3], 'color': "lightgray"},
                {'range': [tank_capacity*0.3, tank_capacity*0.7], 'color': "yellow"},
                {'range': [tank_capacity*0.7, tank_capacity], 'color': "green"}],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': tank_capacity * 0.9}}
    ))
    
    fig.update_layout(height=300)
    st.plotly_chart(fig, use_container_width=True)
    
    st.metric("Tank Capacity", f"{tank_capacity:,} L")
    st.metric("Utilization", f"{(current_level/tank_capacity*100):.1f}%")

with col2:
    st.header("🌧️ Rainfall Forecast & Recommendations")
    
    # Generate forecast
    predictor = SimpleLSTMPredictor()
    dummy_input = np.random.rand(1, 7, 1) * 100
    rain_forecast = predictor.predict(dummy_input).flatten()
    
    # Display forecast chart
    forecast_dates = [datetime.now() + timedelta(days=i) for i in range(7)]
    
    fig2 = go.Figure()
    fig2.add_trace(go.Bar(
        x=forecast_dates,
        y=rain_forecast,
        name="Forecasted Rainfall",
        marker_color='lightblue'
    ))
    fig2.update_layout(
        title="7-Day Rainfall Forecast (mm)",
        xaxis_title="Date",
        yaxis_title="Rainfall (mm)",
        height=300
    )
    st.plotly_chart(fig2, use_container_width=True)

# Optimization recommendations
st.header("💡 AI-Optimized Usage Recommendations")
optimizer = WaterUsageOptimizer()
recommendations = optimizer.optimize(current_level, rain_forecast, tank_capacity)

# Display recommendations in a nice table
rec_df = pd.DataFrame(recommendations)
rec_df['day'] = 'Day ' + rec_df['day'].astype(str)

st.dataframe(rec_df.style.format({
    'rainfall_forecast': '{:.0f} mm',
    'recommended_usage': '{:.0f} L',
    'predicted_tank_level': '{:.0f} L'
}), use_container_width=True)

# Key insights
st.header("📈 Insights")
col1, col2, col3 = st.columns(3)

total_rain = sum(rain_forecast)
avg_usage = np.mean([r['recommended_usage'] for r in recommendations])
water_savings = sum([r['recommended_usage'] for r in recommendations])

with col1:
    st.metric("Total Forecasted Rain", f"{total_rain:.0f} mm")
with col2:
    st.metric("Average Daily Usage", f"{avg_usage:.0f} L")
with col3:
    st.metric("Potential Water Savings", f"{water_savings:.0f} L")

# Footer
st.markdown("---")
st.markdown("**Smart Rainwater Harvesting System** | Using AI for sustainable water management")