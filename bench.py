
import random
import time

from algorithms import binary_search


def benchmark():
    """Compare list, binary search, and set lookup times."""

    sizes = [1_000, 10_000, 100_000, 1_000_000]
    lookup_count = 500

    print(f"{'N':>10} {'List (s)':>12} {'Binary (s)':>12} {'Set (s)':>12}")

    for n in sizes:
        numbers = list(range(n))
        number_set = set(numbers)

        targets = [random.randint(0, n - 1) for _ in range(lookup_count)]

        start = time.perf_counter()
        for target in targets:
            target in numbers
        list_time = time.perf_counter() - start

        start = time.perf_counter()
        for target in targets:
            binary_search(numbers, target)
        binary_time = time.perf_counter() - start

        start = time.perf_counter()
        for target in targets:
            target in number_set
        set_time = time.perf_counter() - start

        print(
            f"{n:>10} "
            f"{list_time:>12.6f} "
            f"{binary_time:>12.6f} "
            f"{set_time:>12.6f}"
        )


if __name__ == "__main__":
    benchmark()
