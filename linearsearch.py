import matplotlib.pyplot as plt

# Simulate linear execution time
array_sizes = [10, 100, 500, 1000, 2000, 5000, 10000]
execution_times = [size * 0.01 for size in array_sizes]  # Simulate a constant multiplier for linear time

# Plot the graph
plt.figure(figsize=(8, 6))
plt.plot(array_sizes, execution_times, marker='o', color='r', label="Execution Time (Simulated)")
plt.title("Linear Search Execution Time vs Array Size (Simulated)")
plt.xlabel("Array Size")
plt.ylabel("Execution Time (ms)")
plt.grid(True)
plt.legend()
plt.show()
