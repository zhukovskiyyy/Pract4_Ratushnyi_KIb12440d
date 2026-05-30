# practical_04_task_1_2.py
# Паралельне
# обчислення
# з multiprocessing

import multiprocessing
import time
import os


def is_prime(
    n: int
) -> bool:
    """
    Перевірка
    числа на простоту.
    """

    if n < 2:
        return False

    if n < 4:
        return True

    if (
        n % 2 == 0
        or
        n % 3 == 0
    ):
        return False

    i = 5

    while (
        i * i <= n
    ):

        if (
            n % i == 0
            or
            n % (i + 2) == 0
        ):
            return False

        i += 6

    return True


def sum_primes_in_range(
    start: int,
    end: int
) -> tuple[
    int,
    int,
    int
]:
    """
    Обчислює суму
    простих чисел
    у діапазоні.

    Returns:
        (
            сума,
            кількість,
            PID
        )
    """

    pid = (
        os.getpid()
    )

    total_sum = 0
    count = 0

    for number in range(
        start,
        end
    ):

        if is_prime(
            number
        ):

            total_sum += (
                number
            )

            count += 1

    print(
        f"[PID {pid}] "
        f"Діапазон "
        f"{start:,} - "
        f"{end:,} "
        f"| Простих: "
        f"{count}"
    )

    return (
        total_sum,
        count,
        pid
    )


def main():

    total_range = (
        1_000_000
    )

    num_workers = 4

    # ==================
    # Розбиття діапазону
    # ==================
    chunk_size = (
        total_range
        // num_workers
    )

    ranges = []

    for i in range(
        num_workers
    ):

        start = (
            i * chunk_size
            if i > 0
            else 2
        )

        end = (
            (i + 1)
            * chunk_size
        )

        # Останній chunk
        if (
            i ==
            num_workers - 1
        ):
            end = (
                total_range
            )

        ranges.append(
            (
                start,
                end
            )
        )

    print(
        "=" * 60
    )

    print(
        "ПОСЛІДОВНЕ "
        "ВИКОНАННЯ"
    )

    print(
        "=" * 60
    )

    # ==================
    # Послідовно
    # ==================
    start_time = (
        time.perf_counter()
    )

    sequential_results = []

    for (
        start,
        end
    ) in ranges:

        result = (
            sum_primes_in_range(
                start,
                end
            )
        )

        sequential_results.append(
            result
        )

    seq_time = (
        time.perf_counter()
        - start_time
    )

    seq_sum = sum(
        result[0]
        for result in
        sequential_results
    )

    seq_count = sum(
        result[1]
        for result in
        sequential_results
    )

    print(
        f"\nСума "
        f"простих: "
        f"{seq_sum:,}"
    )

    print(
        f"Кількість "
        f"простих: "
        f"{seq_count:,}"
    )

    print(
        "\n" +
        "=" * 60
    )

    print(
        "ПАРАЛЕЛЬНЕ "
        "ВИКОНАННЯ"
    )

    print(
        "=" * 60
    )

    # ==================
    # multiprocessing
    # ==================
    start_time = (
        time.perf_counter()
    )

    with (
        multiprocessing
        .Pool(
            processes=
            num_workers
        )
        as pool
    ):

        parallel_results = (
            pool.starmap(
                sum_primes_in_range,
                ranges
            )
        )

    par_time = (
        time.perf_counter()
        - start_time
    )

    par_sum = sum(
        result[0]
        for result in
        parallel_results
    )

    par_count = sum(
        result[1]
        for result in
        parallel_results
    )

    pids = set(
        result[2]
        for result in
        parallel_results
    )

    print(
        f"\nСума "
        f"простих: "
        f"{par_sum:,}"
    )

    print(
        f"Кількість "
        f"простих: "
        f"{par_count:,}"
    )

    print(
        f"PID процесів: "
        f"{pids}"
    )

    print(
        "\n" +
        "=" * 60
    )

    print(
        "ПОРІВНЯННЯ"
    )

    print(
        "=" * 60
    )

    print(
        f"Послідовно: "
        f"{seq_time:.3f} сек"
    )

    print(
        f"Паралельно "
        f"({num_workers} "
        f"процеси): "
        f"{par_time:.3f} сек"
    )

    print(
        f"Прискорення: "
        f"{seq_time / par_time:.2f}x"
    )


if __name__ == "__main__":
    main()