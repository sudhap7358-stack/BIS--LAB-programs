
import random
import math

# Fitness function
def fitness(x):
    return x ** 2

# Initialize parameters
n = 10
iterations = 50
pa = 0.25

# Initialize nests
nests = [random.uniform(-10, 10) for _ in range(n)]

# Cuckoo Search algorithm
for iteration in range(iterations):

    # Find the best nest
    best = min(nests, key=fitness)

    # Generate new solutions using Levy flight
    for i in range(n):

        u = random.gauss(0, 1)
        v = random.gauss(0, 1)

        step = u / (abs(v) ** 0.5 + 0.000001)

        new_solution = nests[i] + 0.1 * step * (
            nests[i] - best
        )

        # Keep solution within limits
        new_solution = max(-10, min(10, new_solution))

        # Replace nest if new solution is better
        if fitness(new_solution) < fitness(nests[i]):
            nests[i] = new_solution

    # Abandon some nests based on discovery probability
    for i in range(n):
        if random.random() < pa:
            nests[i] = random.uniform(-10, 10)

# Find the best solution
best = min(nests, key=fitness)

print("Best Solution:", best)
print("Minimum Fitness:", fitness(best))
