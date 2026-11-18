"""
Pivot Points -- Building and Benchmarking Quicksort
Chapter 4: Divide and Conquer

This starter file scaffolds three parts:
  Part 1: D&C warm-up recursive functions
  Part 2: Quicksort implementation (standard + stretch pivot strategies)
  Part 3: Empirical benchmarking of quicksort on different input shapes

Fill in every TODO. Do not change the function signatures or the entry-point
guard at the bottom of this file.
"""

import time
import random


# ---------------------------------------------------------------------------
# PART 1: Divide & Conquer warm-ups
# ---------------------------------------------------------------------------

def recursive_sum(arr):
    """
    Recursively sum the elements of arr.

    Base case: TODO -- state the base case here (what does an empty list sum to?)
    Recursive case: TODO -- state how the problem shrinks each call
    """
    # TODO: implement the base case check (e.g., if arr is empty, return 0)
    if not arr:
        return 0
    # TODO: implement the recursive case (first element + recursive_sum of the rest)
    return arr[0] + recursive_sum(arr[1:])

    return 0  # placeholder so the function is compile-safe


def recursive_count(arr):
    """
    Recursively count the number of elements in arr.

    Base case: TODO -- state the base case here
    Recursive case: TODO -- state how the problem shrinks each call
    """
    # TODO: implement the base case check (empty list -> 0)
    if not arr:
        return 0
    # TODO: implement the recursive case (1 + recursive_count of the rest)
    return 1 + recursive_count(arr[1:])
    return 0  # placeholder so the function is compile-safe


def recursive_max(arr):
    """
    Recursively find the maximum value in arr.

    Error case: an empty list has no maximum -- raise ValueError.
    Base case: TODO -- state the base case here (hint: single-element list)
    Recursive case: TODO -- state how the problem shrinks each call
    """
    # TODO: if arr is empty, raise ValueError -- the maximum is undefined
    if not arr:
        raise ValueError("Cannot find the maximum of an empty list. ")
    if len(arr) == 1:
        return arr[0]
    # TODO: implement the base case check (single element list -> that element)
    # TODO: implement the recursive case (compare first element to max of rest)
    sub_max = recursive_max(arr[1:])
    return arr[0] if arr[0] > sub_max else sub_max
    return None  # placeholder so the function is compile-safe


def binary_search_recursive(arr, target):
    """
    Recursively search for target in a SORTED list arr.
    Return the index of target if found, else -1.
    """
    def helper(low, high):
        if low > high:
            return -1
        
        mid = (low + high) // 2
        
        if arr[mid] == target:
            return mid
        elif arr[mid] > target:
            return helper(low, mid - 1)
        else:
            return helper(mid + 1, high)

    return helper(0, len(arr) - 1)

# ---------------------------------------------------------------------------
# PART 2: Quicksort
# ---------------------------------------------------------------------------

def quicksort(array, pivot_strategy="first"):
    """
    Sort array using the quicksort divide-and-conquer algorithm.
    Return a NEW list. Do not modify the caller's list.
    """
    # Base case: arrays of length < 2 are already sorted
    if len(array) < 2:
        return list(array)

    # Choose the pivot INDEX based on pivot_strategy
    if pivot_strategy == "first":
        pivot_idx = 0
    elif pivot_strategy == "random":
        pivot_idx = random.randrange(len(array))
    elif pivot_strategy == "middle":
        pivot_idx = len(array) // 2
    else:
        raise ValueError(f"Unknown pivot strategy: {pivot_strategy}")

    # Save the pivot value
    pivot = array[pivot_idx]

    # Build 'rest' -- every element EXCEPT the one at the pivot index.
    # We slice around the pivot index to avoid removing duplicates by value.
    rest = array[:pivot_idx] + array[pivot_idx + 1:]

    # Partition 'rest' into less (< pivot) and greater_or_equal (>= pivot)
    less = [x for x in rest if x < pivot]
    greater_or_equal = [x for x in rest if x >= pivot]

    # Recursively sort both partitions, then concatenate with the pivot in the middle
    return (
        quicksort(less, pivot_strategy)
        + [pivot]
        + quicksort(greater_or_equal, pivot_strategy)
    )

# ---------------------------------------------------------------------------
# PART 3: Empirical worst-case vs average-case investigation
# ---------------------------------------------------------------------------

def measure_time(arr, pivot_strategy):
    """
    Time how long quicksort takes to sort a COPY of arr using the given
    pivot_strategy.
    """
    # 1. Record the start time
    start = time.perf_counter()

    # 2. Attempt to sort inside a try-except block to catch RecursionError
    try:
        sorted_arr = quicksort(list(arr), pivot_strategy)
    except RecursionError:
        return None

    # 3. Record the elapsed time
    elapsed = time.perf_counter() - start

    # 4. Verify correctness
    if sorted_arr != sorted(arr):
        raise RuntimeError("The array was not sorted correctly!")

    return elapsed

def run_benchmark(unsorted_list, sorted_list, reverse_sorted_list):
    """
    Measure and print the execution times for different input shapes and pivot strategies.
    """
    input_shapes = {
        "unsorted": unsorted_list,
        "sorted": sorted_list,
        "reverse sorted": reverse_sorted_list,
    }
    pivot_strategies = ["first", "random"]

    # Print a formatted table header
    print(f"{'Input Shape':<16} | {'Pivot Strategy':<14} | {'Time/Result':<16}")
    print("-" * 52)

    # Nested loops to test every combination
    for shape_name, data in input_shapes.items():
        for strategy in pivot_strategies:
            elapsed = measure_time(data, strategy)
            
            if elapsed is None:
                result_text = "RecursionError"
            else:
                result_text = f"{elapsed:.6f} s"
                
            print(f"{shape_name:<16} | {strategy:<14} | {result_text:<16}")
# ---------------------------------------------------------------------------
# Entry point -- this scaffolding is already written for you. Do not change the
# function name, the data it builds, or the guard below.
# ---------------------------------------------------------------------------

def main():
    # Seeded so the random pivot and the shuffled list are reproducible for
    # everyone in the class.
    random.seed(42)

    sample_numbers = [4, 7, 1, 9, 3, 8, 2, 6, 5, 10, 0, -3]

    print("Part 1: Divide & Conquer warm-ups")
    print("recursive_sum:", recursive_sum(sample_numbers))
    print("recursive_count:", recursive_count(sample_numbers))
    print("recursive_max:", recursive_max(sample_numbers))

    sorted_sample = sorted(sample_numbers)

    print(
        "binary_search_recursive (target=8):",
        binary_search_recursive(sorted_sample, 8),
    )
    print(
        "binary_search_recursive (target=99):",
        binary_search_recursive(sorted_sample, 99),
    )

    print("\nPart 2: Quicksort")
    print("first pivot:", quicksort(sample_numbers, "first"))
    print("random pivot:", quicksort(sample_numbers, "random"))
    print("middle pivot:", quicksort(sample_numbers, "middle"))

    print("\nPart 3: Benchmark")

    # All three shapes hold the SAME values in different orders, so any timing
    # difference comes from the ordering and the pivot rule -- nothing else.
    n = 1000

    sorted_list = list(range(n))
    reverse_sorted_list = list(reversed(sorted_list))
    unsorted_list = sorted_list.copy()
    random.shuffle(unsorted_list)

    run_benchmark(
        unsorted_list,
        sorted_list,
        reverse_sorted_list,
    )


if __name__ == "__main__":
    main()
