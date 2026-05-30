# practical_04_task_3_1.py
# ThreadPoolExecutor
# vs
# ProcessPoolExecutor

from concurrent.futures import (
    ThreadPoolExecutor,
    ProcessPoolExecutor,
    as_completed,
)

import time
import hashlib


def io_bound_task(
    url: str
) -> dict:
    """
    Імітація
    I/O-bound задачі.
    """

    time.sleep(0.5)

    return {
        "url":
            url,

        "status":
            200,

        "size":
            len(url) * 42
    }


def cpu_bound_task(
    n: int
) -> dict:
    """
    CPU-bound задача.
    """

    hasher = (
        hashlib.sha256()
    )

    for i in range(n):

        hasher.update(
            str(i)
            .encode()
        )

    return {
        "n":
            n,

        "hash":
            hasher
            .hexdigest()[:16]
    }


def risky_task(
    value: int
) -> float:
    """
    Задача,
    що може
    викликати
    exception.
    """

    if value == 0:

        raise ZeroDivisionError(
            "Ділення "
            "на нуль!"
        )

    if value < 0:

        raise ValueError(
            f"Від'ємне "
            f"значення: "
            f"{value}"
        )

    return (
        1000.0
        / value
    )


def benchmark_io_bound():
    """
    Порівняння
    ThreadPoolExecutor
    для I/O-bound.
    """

    urls = [
        f"https://api.example.com/data/{i}"
        for i in range(20)
    ]

    print(
        "\nПослідовне "
        "виконання..."
    )

    # ==================
    # Послідовно
    # ==================
    start = (
        time.perf_counter()
    )

    sequential_results = []

    for url in urls:

        result = (
            io_bound_task(
                url
            )
        )

        sequential_results.append(
            result
        )

    seq_time = (
        time.perf_counter()
        - start
    )

    print(
        f"Час: "
        f"{seq_time:.2f} сек"
    )

    print(
        "\nThreadPoolExecutor..."
    )

    # ==================
    # ThreadPoolExecutor
    # ==================
    start = (
        time.perf_counter()
    )

    with ThreadPoolExecutor(
        max_workers=5
    ) as executor:

        parallel_results = list(
            executor.map(
                io_bound_task,
                urls
            )
        )

    par_time = (
        time.perf_counter()
        - start
    )

    print(
        f"Час: "
        f"{par_time:.2f} сек"
    )

    print(
        f"Прискорення: "
        f"{seq_time / par_time:.2f}x"
    )

    print(
        f"Оброблено: "
        f"{len(parallel_results)} "
        f"URL"
    )


def benchmark_cpu_bound():
    """
    Порівняння
    ProcessPoolExecutor
    для CPU-bound.
    """

    tasks = [
        500_000
    ] * 8

    print(
        "\nПослідовне "
        "виконання..."
    )

    # ==================
    # Послідовно
    # ==================
    start = (
        time.perf_counter()
    )

    sequential_results = []

    for task in tasks:

        result = (
            cpu_bound_task(
                task
            )
        )

        sequential_results.append(
            result
        )

    seq_time = (
        time.perf_counter()
        - start
    )

    print(
        f"Час: "
        f"{seq_time:.2f} сек"
    )

    print(
        "\nProcessPoolExecutor..."
    )

    # ==================
    # ProcessPoolExecutor
    # ==================
    start = (
        time.perf_counter()
    )

    with ProcessPoolExecutor(
        max_workers=4
    ) as executor:

        parallel_results = list(
            executor.map(
                cpu_bound_task,
                tasks
            )
        )

    par_time = (
        time.perf_counter()
        - start
    )

    print(
        f"Час: "
        f"{par_time:.2f} сек"
    )

    print(
        f"Прискорення: "
        f"{seq_time / par_time:.2f}x"
    )

    print(
        f"Оброблено: "
        f"{len(parallel_results)} "
        f"задач"
    )


def handle_exceptions():
    """
    Обробка
    виключень
    через Future.
    """

    values = [
        10,
        5,
        0,
        -3,
        8,
        2
    ]

    print(
        "\nsubmit() + "
        "as_completed()"
    )

    with ThreadPoolExecutor(
        max_workers=4
    ) as executor:

        futures = {
            executor.submit(
                risky_task,
                value
            ): value

            for value
            in values
        }

        for future in (
            as_completed(
                futures
            )
        ):

            value = (
                futures[
                    future
                ]
            )

            try:

                result = (
                    future
                    .result()
                )

                print(
                    f"[OK] "
                    f"{value} -> "
                    f"{result:.2f}"
                )

            except Exception as e:

                print(
                    f"[ERROR] "
                    f"{value}: "
                    f"{e}"
                )


def main():

    print(
        "=" * 60
    )

    print(
        "=== I/O-bound:"
        " ThreadPoolExecutor ==="
    )

    print(
        "=" * 60
    )

    benchmark_io_bound()

    print(
        "\n" +
        "=" * 60
    )

    print(
        "=== CPU-bound:"
        " ProcessPoolExecutor ==="
    )

    print(
        "=" * 60
    )

    benchmark_cpu_bound()

    print(
        "\n" +
        "=" * 60
    )

    print(
        "=== Обробка "
        "виключень ==="
    )

    print(
        "=" * 60
    )

    handle_exceptions()


if __name__ == "__main__":
    main()