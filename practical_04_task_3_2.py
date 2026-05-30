# practical_04_task_3_2.py
# Producer-Consumer
# + демонстрація
# дедлоку

import threading
import queue
import time
import random


class Task:
    """
    Завдання
    для обробки.
    """

    def __init__(
        self,
        task_id: int,
        data: str,
        priority: int = 0
    ):
        self.task_id = (
            task_id
        )

        self.data = data

        self.priority = (
            priority
        )

        self.created_at = (
            time.time()
        )

    def __repr__(
        self
    ):
        return (
            f"Task("
            f"id={self.task_id}, "
            f"data='{self.data}')"
        )


def producer(
    task_queue:
    queue.Queue,
    num_tasks: int,
    producer_id: int
) -> None:
    """
    Виробник:
    створює задачі.
    """

    for i in range(
        num_tasks
    ):

        task = Task(
            task_id=
            producer_id * 100
            + i,

            data=
            f"Дані від "
            f"виробника "
            f"{producer_id}, "
            f"пакет {i}",

            priority=
            random.randint(
                1,
                5
            ),
        )

        task_queue.put(
            task
        )

        print(
            f"[Виробник-"
            f"{producer_id}] "
            f"Створив: "
            f"{task}"
        )

        time.sleep(
            random.uniform(
                0.1,
                0.3
            )
        )

    # Signal stop
    task_queue.put(
        None
    )


def consumer(
    task_queue:
    queue.Queue,
    consumer_id: int,
    results: list,
    results_lock:
    threading.Lock
) -> None:
    """
    Споживач:
    обробка задач.
    """

    while True:

        try:

            task = (
                task_queue.get(
                    timeout=2
                )
            )

        except (
            queue.Empty
        ):

            print(
                f"[Споживач-"
                f"{consumer_id}] "
                f"Черга "
                f"порожня"
            )

            break

        if task is None:

            # Передати stop
            task_queue.put(
                None
            )

            task_queue.task_done()

            break

        process_time = (
            random.uniform(
                0.2,
                0.6
            )
        )

        print(
            f"  "
            f"[Споживач-"
            f"{consumer_id}] "
            f"Обробка "
            f"{task.task_id}"
        )

        time.sleep(
            process_time
        )

        result = {
            "task_id":
                task.task_id,

            "consumer":
                consumer_id,

            "time":
                process_time
        }

        with results_lock:

            results.append(
                result
            )

        task_queue.task_done()


def producer_consumer_demo():
    """
    Producer-
    Consumer demo.
    """

    task_queue = (
        queue.Queue(
            maxsize=5
        )
    )

    results = []

    results_lock = (
        threading.Lock()
    )

    num_producers = 2
    num_consumers = 3
    tasks_per_producer = 5

    producers = []
    consumers = []

    print(
        "\n=== "
        "Producer-"
        "Consumer ==="
    )

    # ==================
    # Consumers
    # ==================
    for i in range(
        num_consumers
    ):

        thread = (
            threading.Thread(
                target=
                consumer,

                args=(
                    task_queue,
                    i,
                    results,
                    results_lock
                )
            )
        )

        consumers.append(
            thread
        )

        thread.start()

    # ==================
    # Producers
    # ==================
    for i in range(
        num_producers
    ):

        thread = (
            threading.Thread(
                target=
                producer,

                args=(
                    task_queue,
                    tasks_per_producer,
                    i
                )
            )
        )

        producers.append(
            thread
        )

        thread.start()

    for thread in (
        producers
    ):
        thread.join()

    task_queue.join()

    for thread in (
        consumers
    ):
        thread.join()

    avg_time = (
        sum(
            item["time"]
            for item
            in results
        )
        /
        len(results)
    )

    print(
        f"\nОброблено "
        f"задач: "
        f"{len(results)}"
    )

    print(
        f"Середній "
        f"час "
        f"обробки: "
        f"{avg_time:.2f} сек"
    )


def deadlock_demo():
    """
    Демонстрація
    дедлоку.
    """

    lock_a = (
        threading.Lock()
    )

    lock_b = (
        threading.Lock()
    )

    deadlock_detected = (
        threading.Event()
    )

    def worker_1():

        lock_a.acquire()

        print(
            "[Worker-1] "
            "Lock A"
        )

        time.sleep(
            0.1
        )

        acquired = (
            lock_b.acquire(
                timeout=2
            )
        )

        if not acquired:

            print(
                "[Worker-1] "
                "ДЕДЛОК!"
            )

            deadlock_detected.set()

            lock_a.release()

            return

        print(
            "[Worker-1] "
            "Lock B"
        )

        lock_b.release()
        lock_a.release()

    def worker_2():

        lock_b.acquire()

        print(
            "[Worker-2] "
            "Lock B"
        )

        time.sleep(
            0.1
        )

        acquired = (
            lock_a.acquire(
                timeout=2
            )
        )

        if not acquired:

            print(
                "[Worker-2] "
                "ДЕДЛОК!"
            )

            deadlock_detected.set()

            lock_b.release()

            return

        print(
            "[Worker-2] "
            "Lock A"
        )

        lock_a.release()
        lock_b.release()

    def safe_worker_1():

        with lock_a:

            time.sleep(
                0.1
            )

            with lock_b:

                print(
                    "[SAFE-1] "
                    "A -> B"
                )

    def safe_worker_2():

        with lock_a:

            time.sleep(
                0.1
            )

            with lock_b:

                print(
                    "[SAFE-2] "
                    "A -> B"
                )

    # ==================
    # Deadlock demo
    # ==================
    print(
        "\n=== "
        "Потенційний "
        "дедлок ==="
    )

    t1 = (
        threading.Thread(
            target=
            worker_1
        )
    )

    t2 = (
        threading.Thread(
            target=
            worker_2
        )
    )

    t1.start()
    t2.start()

    t1.join()
    t2.join()

    if (
        deadlock_detected
        .is_set()
    ):

        print(
            ">>> "
            "Дедлок "
            "виявлено!"
        )

    else:

        print(
            ">>> "
            "Дедлок "
            "не виник"
        )

    # ==================
    # Safe version
    # ==================
    print(
        "\n=== "
        "Безпечна "
        "версія ==="
    )

    t3 = (
        threading.Thread(
            target=
            safe_worker_1
        )
    )

    t4 = (
        threading.Thread(
            target=
            safe_worker_2
        )
    )

    t3.start()
    t4.start()

    t3.join()
    t4.join()

    print(
        ">>> "
        "Дедлоку "
        "немає"
    )


def main():

    print(
        "=" * 60
    )

    print(
        "Producer-"
        "Consumer"
    )

    print(
        "=" * 60
    )

    producer_consumer_demo()

    print(
        "\n" +
        "=" * 60
    )

    print(
        "Дедлок"
    )

    print(
        "=" * 60
    )

    deadlock_demo()


if __name__ == "__main__":
    main()