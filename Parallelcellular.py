
import random

# Fitness function
def fitness(x):
    return x ** 2

# Initialize parameters
size = 3
iterations = 20

# Initialize cellular grid
grid = [
    [random.uniform(0, 10) for j in range(size)]
    for i in range(size)
]

# Parallel Cellular Algorithm
for iteration in range(iterations):

    new_grid = [row.copy() for row in grid]

    for i in range(size):
        for j in range(size):

            neighbors = []

            # Find neighbouring cells
            for di in [-1, 0, 1]:
                for dj in [-1, 0, 1]:

                    ni = i + di
                    nj = j + dj

                    if (0 <= ni < size and
                        0 <= nj < size and
                        (di != 0 or dj != 0)):

                        neighbors.append(grid[ni][nj])

            # Select the best neighbour
            best_neighbor = max(neighbors, key=fitness)

            # Update cell state
            new_grid[i][j] = (
                grid[i][j] + best_neighbor
            ) / 2

            # Apply random mutation
            if random.random() < 0.1:
                new_grid[i][j] = random.uniform(0, 10)

    # Update the entire grid
    grid = new_grid

# Find the best cell
best = max(
    [cell for row in grid for cell in row],
    key=fitness
)

print("Best Solution:", best)
print("Maximum Fitness:", fitness(best))
