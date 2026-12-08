
import random

# Gene expression: Convert binary genes into integer
def expression(genes):
    binary = "".join(map(str, genes))
    return int(binary, 2)

# Fitness function
def fitness(genes):
    x = expression(genes)
    return x ** 2

# Initialize parameters
population_size = 10
gene_length = 5
generations = 20
mutation_rate = 0.1

# Generate initial population
population = [
    [random.randint(0, 1) for _ in range(gene_length)]
    for _ in range(population_size)
]

# Gene Expression Algorithm
for gen in range(generations):

    # Evaluate fitness
    population.sort(key=fitness, reverse=True)

    # Selection
    parents = population[:5]

    new_population = parents.copy()

    # Crossover
    while len(new_population) < population_size:

        p1, p2 = random.sample(parents, 2)

        child = p1[:2] + p2[2:]

        # Mutation
        for i in range(gene_length):
            if random.random() < mutation_rate:
                child[i] = 1 - child[i]

        new_population.append(child)

    population = new_population

# Find best genetic sequence
best = max(population, key=fitness)

# Perform gene expression
solution = expression(best)

print("Best Genes:", best)
print("Expressed Solution:", solution)
print("Maximum Fitness:", fitness(best))
