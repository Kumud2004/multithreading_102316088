import numpy as np
import time
import matplotlib.pyplot as plt
from concurrent.futures import ThreadPoolExecutor

NUM_MATRICES = 500
SIZE = 5000

# Constant matrix
B = np.random.rand(SIZE, SIZE)

# Random matrices
matrices = [np.random.rand(SIZE, SIZE) for _ in range(NUM_MATRICES)]

def multiply_matrix(A):
    return np.dot(A, B)

times = []

for threads in range(1, 9):
    start = time.time()

    with ThreadPoolExecutor(max_workers=threads) as executor:
        results = list(executor.map(multiply_matrix, matrices))

    end = time.time()

    total_time = (end - start) / 60
    times.append(total_time)

    print(f"Threads={threads}, Time={total_time:.2f} min")

# Table
print("\nThreads   Time(min)")
for i in range(8):
    print(f"{i+1}\t\t{times[i]:.2f}")

# Graph
plt.plot(range(1,9), times, marker='o')
plt.xlabel("Threads")
plt.ylabel("Time (min)")
plt.title("Execution Time vs Threads")
plt.grid(True)
plt.show()