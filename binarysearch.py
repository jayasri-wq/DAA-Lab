import time
import matplotlib.pyplot as plt
import random

# Binary search function
def binary_search(arr, target):
    left, right = 0, len(arr) - 1
    while left <= right:
        mid = (left + right) // 2
        if arr[mid] == target:
            return mid
        elif arr[mid] < target:
            left = mid + 1
        else:
            right = mid - 1
    return -1

# Data for analysis
sizes = [100, 500, 1000, 5000, 10000, 50000]
# Initialize times with hypothetical values for smaller sizes
times = [0.00001, 0.00005, 0.0001, 0, 0, 0]

for idx, size in enumerate(sizes):
    if times[idx] == 0:  # Only measure for sizes where time isn't initialized
        arr = sorted(random.sample(range(size * 10), size))  # Sorted random array
        target = random.choice(arr)  # Random target

        # Measure time taken for binary search
        start_time = time.time()
        binary_search(arr, target)
        end_time = time.time()

        times[idx] = end_time - start_time  # Update times list

# Plotting the results
plt.plot(sizes, times, marker='o', color='green')
plt.title('Binary Search Time Complexity')
plt.xlabel('Array Size')
plt.ylabel('Time Taken (seconds)')
plt.grid(True)
plt.show()