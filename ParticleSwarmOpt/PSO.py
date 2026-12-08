
import random

# Fitness function
def fitness(x):
    return x ** 2

# Initialize parameters
particles = 10
iterations = 50

w = 0.5
c1 = 1.5
c2 = 1.5

# Initialize particle positions and velocities
position = [random.uniform(-10, 10)
            for _ in range(particles)]

velocity = [random.uniform(-1, 1)
            for _ in range(particles)]

# Personal best and global best
pbest = position.copy()
gbest = min(pbest, key=fitness)

# PSO algorithm
for iteration in range(iterations):

    for i in range(particles):

        r1 = random.random()
        r2 = random.random()

        # Update velocity
        velocity[i] = (
            w * velocity[i]
            + c1 * r1 * (pbest[i] - position[i])
            + c2 * r2 * (gbest - position[i])
        )

        # Update position
        position[i] += velocity[i]

        # Update personal best
        if fitness(position[i]) < fitness(pbest[i]):
            pbest[i] = position[i]

    # Update global best
    current_best = min(pbest, key=fitness)

    if fitness(current_best) < fitness(gbest):
        gbest = current_best

print("Best Position:", gbest)
print("Minimum Fitness:", fitness(gbest))
