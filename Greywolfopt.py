
import random


def fitness(x):
    return x ** 2

n = 10
iterations = 50

wolves = [random.uniform(-10, 10) for _ in range(n)]

for iteration in range(iterations):
    wolves.sort(key=fitness)
    alpha = wolves[0]
    beta = wolves[1]
    delta = wolves[2]

    # Decrease parameter a gradually
    a = 2 - iteration * (2 / iterations)

    # Update wolf positions
    for i in range(n):

        # Alpha wolf
        A1 = 2 * a * random.random() - a
        C1 = 2 * random.random()
        D1 = abs(C1 * alpha - wolves[i])
        X1 = alpha - A1 * D1

        # Beta wolf
        A2 = 2 * a * random.random() - a
        C2 = 2 * random.random()
        D2 = abs(C2 * beta - wolves[i])
        X2 = beta - A2 * D2

        # Delta wolf
        A3 = 2 * a * random.random() - a
        C3 = 2 * random.random()
        D3 = abs(C3 * delta - wolves[i])
        X3 = delta - A3 * D3

        # Calculate new position
        wolves[i] = (X1 + X2 + X3) / 3

        # Restrict position
        wolves[i] = max(-10, min(10, wolves[i]))

# Find the best wolf
best = min(wolves, key=fitness)

print("Best Solution:", best)
print("Minimum Fitness:", fitness(best))
