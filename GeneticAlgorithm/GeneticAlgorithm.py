
import random

# Fitness function
def fitness(x):
    return x ** 2

# Initialize parameters
population_size = 10
generations = 20
mutation_rate = 0.1

# Generate initial population
population = [random.randint(0, 31)
              for _ in range(population_size)]

# Genetic Algorithm
for gen in range(generations):

    # Evaluate fitness and select best individuals
    population.sort(key=fitness, reverse=True)
    parents = population[:5]

    new_population = parents.copy()

    # Crossover
    while len(new_population) < population_size:
        p1, p2 = random.sample(parents, 2)

        child = (p1 + p2) // 2

        # Mutation
        if random.random() < mutation_rate:
            child = random.randint(0, 31)

        new_population.append(child)

    population = new_population

# Find best solution
best = max(population, key=fitness)

print("Best Solution:", best)
print("Maximum Fitness:", fitness(best))
