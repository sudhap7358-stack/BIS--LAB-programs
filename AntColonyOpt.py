
import random

# Distance matrix between cities
distance = [
    [0, 10, 15, 20],
    [10, 0, 35, 25],
    [15, 35, 0, 30],
    [20, 25, 30, 0]
]

# Initialize parameters
n = 4
ants = 5
iterations = 20

alpha = 1
beta = 2
rho = 0.5

# Initialize pheromone matrix
pheromone = [[1 for j in range(n)] for i in range(n)]

best_path = None
best_distance = float('inf')

# ACO algorithm
for iteration in range(iterations):

    for ant in range(ants):

        path = [0]
        unvisited = list(range(1, n))

        # Construct a path
        while unvisited:

            current = path[-1]
            probabilities = []

            for city in unvisited:
                p = pheromone[current][city] ** alpha
                h = (1 / distance[current][city]) ** beta
                probabilities.append(p * h)

            total = sum(probabilities)
            probabilities = [p / total for p in probabilities]

            next_city = random.choices(
                unvisited, weights=probabilities
            )[0]

            path.append(next_city)
            unvisited.remove(next_city)

        # Calculate total distance
        total_distance = 0

        for i in range(n - 1):
            total_distance += distance[path[i]][path[i+1]]

        total_distance += distance[path[-1]][path[0]]

        # Update best path
        if total_distance < best_distance:
            best_distance = total_distance
            best_path = path.copy()

        # Deposit pheromones
        for i in range(n):
            a = path[i]
            b = path[(i + 1) % n]

            pheromone[a][b] += 1 / total_distance
            pheromone[b][a] += 1 / total_distance

    # Pheromone evaporation
    for i in range(n):
        for j in range(n):
            pheromone[i][j] *= (1 - rho)

print("Best Path:", best_path + [best_path[0]])
print("Shortest Distance:", best_distance)
