
import random

# --- Constants and Configuration ---
# Water Tank Parameters
TANK_CAPACITY = 2000  # Liters
INITIAL_TANK_LEVEL = 1000 # Liters
MIN_BUFFER = 500      # Liters (desired minimum level)

# Forecasted rainwater collection for the next 7 days (in Liters)
# Example: Day 0 = 0L, Day 1 = 300L, etc.
FORECASTED_RAINWATER = [0, 300, 400, 0, 0, 800, 100]

# Genetic Algorithm Parameters
POPULATION_SIZE = 100
GENERATIONS = 200
MUTATION_RATE = 0.01
TOURNAMENT_SIZE = 5
MAX_DAILY_CONSUMPTION = 400 # Max reasonable daily usage
DAYS = 7

# --- Genetic Algorithm Core Functions ---

def create_individual():
    """Creates a single random 7-day consumption schedule."""
    return [random.randint(0, MAX_DAILY_CONSUMPTION) for _ in range(DAYS)]

def calculate_fitness(individual):
    """
    Calculates the fitness of a given schedule (individual).
    A higher score is better.
    - Penalizes tank overflow (wasted rainwater).
    - Penalizes dropping below the minimum buffer.
    - Rewards a higher final tank level.
    """
    current_level = INITIAL_TANK_LEVEL
    total_overflow = 0
    buffer_penalty = 0

    for i in range(DAYS):
        # 1. Rainwater is added
        current_level += FORECASTED_RAINWATER[i]

        # 2. Check for overflow after rain
        overflow = max(0, current_level - TANK_CAPACITY)
        total_overflow += overflow
        current_level -= overflow

        # 3. Water is consumed
        consumption = individual[i]
        current_level -= consumption

        # 4. Ensure tank level doesn't go below zero
        if current_level < 0:
            # This implies needing external water, a high penalty.
            buffer_penalty += abs(current_level) * 10 # Heavy penalty
            current_level = 0

        # 5. Penalize for dropping below the desired buffer
        if current_level < MIN_BUFFER:
            buffer_penalty += (MIN_BUFFER - current_level)

    # Fitness is a combination of rewarding final level and penalizing waste/shortages
    # We want to minimize overflow and buffer penalties.
    fitness = (current_level * 2) - (total_overflow * 5) - buffer_penalty
    return fitness

def tournament_selection(population, fitnesses):
    """Selects an individual from the population using tournament selection."""
    tournament = random.sample(list(zip(population, fitnesses)), TOURNAMENT_SIZE)
    # Sort by fitness (the second element of the tuple) in descending order
    tournament.sort(key=lambda x: x[1], reverse=True)
    return tournament[0][0]

def crossover(parent1, parent2):
    """Performs single-point crossover between two parents."""
    crossover_point = random.randint(1, DAYS - 1)
    child = parent1[:crossover_point] + parent2[crossover_point:]
    return child

def mutate(individual):
    """Mutates an individual's schedule with a small probability."""
    for i in range(DAYS):
        if random.random() < MUTATION_RATE:
            individual[i] = random.randint(0, MAX_DAILY_CONSUMPTION)
    return individual

# --- Main Execution ---

def run_genetic_algorithm():
    """Initializes and runs the genetic algorithm."""
    # 1. Create initial population
    population = [create_individual() for _ in range(POPULATION_SIZE)]

    best_overall_individual = None
    best_overall_fitness = -float('inf')

    # 2. Evolve for a number of generations
    for _ in range(GENERATIONS):
        # Calculate fitness for the entire population
        fitnesses = [calculate_fitness(ind) for ind in population]

        # Track the best individual found so far
        for i in range(POPULATION_SIZE):
            if fitnesses[i] > best_overall_fitness:
                best_overall_fitness = fitnesses[i]
                best_overall_individual = population[i]

        # Create the next generation
        new_population = []
        for _ in range(POPULATION_SIZE):
            parent1 = tournament_selection(population, fitnesses)
            parent2 = tournament_selection(population, fitnesses)
            child = crossover(parent1, parent2)
            mutated_child = mutate(child)
            new_population.append(mutated_child)
        
        population = new_population

    return best_overall_individual

def print_schedule_details(schedule):
    """Prints the results of the optimized schedule in a readable format."""
    print("--- Optimized Water Usage Schedule ---\n")
    print(f"Recommended Daily Consumption (Liters): {schedule}\n")
    print("--- Day-by-Day Simulation ---\n")
    print(f"{'Day':<5} | {'Start Level':<12} | {'Rainfall':<10} | {'Usage':<8} | {'Overflow':<10} | {'End Level':<12}")
    print("-" * 75)

    current_level = INITIAL_TANK_LEVEL
    total_overflow = 0
    total_consumption = 0

    for i in range(DAYS):
        day_start_level = current_level
        rain = FORECASTED_RAINWATER[i]
        consumption = schedule[i]

        current_level += rain
        overflow = max(0, current_level - TANK_CAPACITY)
        total_overflow += overflow
        current_level -= overflow
        
        current_level -= consumption
        if current_level < 0:
            current_level = 0

        print(f"{i:<5} | {day_start_level:<12.0f} | {rain:<10.0f} | {consumption:<8.0f} | {overflow:<10.0f} | {current_level:<12.0f}")
        total_consumption += consumption

    print("-" * 75)
    print(f"\nTotal Consumption: {total_consumption} Liters")
    print(f"Total Overflow (Wasted): {total_overflow:.0f} Liters")
    print(f"Final Tank Level: {current_level:.0f} Liters")

if __name__ == "__main__":
    print("Running genetic algorithm to optimize water usage...")
    optimized_schedule = run_genetic_algorithm()
    print_schedule_details(optimized_schedule)
