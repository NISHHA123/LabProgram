import random
import time


# ---------------- Interpolation Search ----------------
def interpolation_search(arr, key):
    low = 0
    high = len(arr) - 1
    probes = 0

    while low <= high and arr[low] <= key <= arr[high]:
        probes += 1

        # If only one element remains
        if arr[low] == arr[high]:
            if arr[low] == key:
                return low, probes
            return -1, probes

        # Estimate the position
        pos = low + ((key - arr[low]) * (high - low)) // (arr[high] - arr[low])

        if pos < low or pos > high:
            break

        if arr[pos] == key:
            return pos, probes
        elif arr[pos] < key:
            low = pos + 1
        else:
            high = pos - 1

    return -1, probes


# ---------------- Dataset Creation ----------------
def manual_input():
    arr = list(map(int, input("Enter elements separated by spaces: ").split()))
    return arr


def random_uniform_dataset(size):
    start = random.randint(1, 20)
    step = random.randint(1, 10)
    return [start + i * step for i in range(size)]


def random_non_uniform_dataset(size):
    arr = []
    value = random.randint(1, 10)
    for _ in range(size):
        value += random.randint(1, 50)  # irregular gaps
        arr.append(value)
    return arr


# ---------------- Main Program ----------------
print("INTERPOLATION SEARCH ON USER-DEFINED DATASETS")
print("1. Uniform Dataset")
print("2. Non-Uniform Dataset")

choice = int(input("Enter your choice (1/2): "))

print("\nData Entry Method")
print("1. Manual Input")
print("2. Random Generation")

method = int(input("Enter choice (1/2): "))

# Generate dataset
if method == 1:
    data = manual_input()
else:
    size = int(input("Enter dataset size: "))
    if choice == 1:
        data = random_uniform_dataset(size)
    else:
        data = random_non_uniform_dataset(size)

print("\nDataset:")
print(data)

# Check sorting
if data != sorted(data):
    sort_choice = input("\nDataset is unsorted. Sort it? (y/n): ")
    if sort_choice.lower() == 'y':
        data.sort()
        print("Sorted Dataset:")
        print(data)
    else:
        print("Interpolation search requires sorted data.")
        exit()

# Search key
key = int(input("\nEnter element to search: "))

# Measure execution time
start_time = time.perf_counter()
index, probes = interpolation_search(data, key)
end_time = time.perf_counter()

execution_time = (end_time - start_time) * 1e6  # microseconds

# Display result
print("\n----- Search Result -----")
if index != -1:
    print("Key Found")
    print("Index Position:", index)
else:
    print("Key Not Found")

print("Number of Probes/Comparisons:", probes)
print("Execution Time: {:.3f} microseconds".format(execution_time))


# ---------------- Performance Comparison ----------------
print("\n----- Performance Comparison -----")

size = 10000
uniform_data = random_uniform_dataset(size)
non_uniform_data = random_non_uniform_dataset(size)

search_key = uniform_data[size // 2]

# Uniform dataset
start = time.perf_counter()
_, probes_uniform = interpolation_search(uniform_data, search_key)
end = time.perf_counter()
time_uniform = (end - start) * 1e6

# Non-uniform dataset
search_key2 = non_uniform_data[size // 2]
start = time.perf_counter()
_, probes_nonuniform = interpolation_search(non_uniform_data, search_key2)
end = time.perf_counter()
time_nonuniform = (end - start) * 1e6

print("Uniform Dataset:")
print("Probes =", probes_uniform)
print("Execution Time = {:.3f} microseconds".format(time_uniform))

print("\nNon-Uniform Dataset:")
print("Probes =", probes_nonuniform)
print("Execution Time = {:.3f} microseconds".format(time_nonuniform))

print("\nObservation:")
print("Interpolation search is more efficient for uniformly distributed data.")
print("For non-uniform data, the number of probes and execution time may increase.")