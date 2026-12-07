
import time
from collections.abc import Callable

import numpy as np


def make_numbers(n: int, seed: int = 42) -> np.ndarray:
    """Return n random floats between 0 and 1."""

    if n <= 0:
        raise ValueError("n must be greater than 0")

    rng = np.random.default_rng(seed)
    return rng.random(n)


def sum_squares_loop(values: list[float]) -> float:
    """Sum of squares using a plain Python for loop."""

    total = 0.0

    for value in values:
        total += value ** 2

    return total


def sum_squares_numpy(values: np.ndarray) -> float:
    """Sum of squares using NumPy, with no loop."""

    return float(np.sum(values ** 2))


def time_it(func: Callable, *args, repeats: int = 5) -> float:
    """Run func(*args) several times; return the fastest time in seconds."""

    if repeats <= 0:
        raise ValueError("repeats must be greater than 0")

    times = []

    for _ in range(repeats):
        start = time.perf_counter()

        func(*args)

        end = time.perf_counter()

        elapsed = end - start
        times.append(elapsed)

    return min(times)


def main() -> None:
    # TODO 1: Generate 1,000,000 random numbers
    numbers = make_numbers(1_000_000)

    print("----- ARRAY INFORMATION -----")
    print("Shape:", numbers.shape)
    print("Data type:", numbers.dtype)
    print("Memory usage:", numbers.nbytes, "bytes")

    # TODO 2: Time the loop version and NumPy version
    print("\n----- PERFORMANCE COMPARISON -----")

    numbers_list = numbers.tolist()

    loop_time = time_it(sum_squares_loop, numbers_list)
    numpy_time = time_it(sum_squares_numpy, numbers)

    # TODO 3: Print both times and calculate speed difference
    print(f"Python loop time: {loop_time:.6f} seconds")
    print(f"NumPy time:       {numpy_time:.6f} seconds")

    if numpy_time > 0:
        speedup = loop_time / numpy_time
        print(f"NumPy is {speedup:.2f}x faster")

    # TODO 4: Broadcasting demonstration
    print("\n----- NUMPY BROADCASTING -----")

    rng = np.random.default_rng(42)

    data = rng.random((1000, 3))

    column_means = data.mean(axis=0)

    result = data - column_means

    print("Original shape:", data.shape)
    print("Column means:", column_means)
    print("Centered column means:", result.mean(axis=0))
    print("Are column means approximately zero?",
          np.allclose(result.mean(axis=0), 0))

    # TODO 5: View vs Copy demonstration
    print("\n----- VIEW VS COPY -----")

    original = np.array([10, 20, 30, 40, 50])

    view = original[1:4]
    copy = original[1:4].copy()

    # PREDICTION BEFORE RUNNING:
    # view[0] = 999 will also change original.
    # copy[1] = 888 will NOT change original.
    #
    # Expected original:
    # [10, 999, 30, 40, 50]
    #
    # Expected view:
    # [999, 30, 40]
    #
    # Expected copy:
    # [20, 888, 40]

    view[0] = 999
    copy[1] = 888

    print("Original:", original)
    print("View:", view)
    print("Copy:", copy)


if __name__ == "__main__":
    main()

