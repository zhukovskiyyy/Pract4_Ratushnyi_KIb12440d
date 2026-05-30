# practical_04_task_2_2.py
# Semaphore + Event
# для управління
# конкурентним доступом

import threading
import time
import random


class ConnectionPool:
    """
    Пул з'єднань
    із Semaphore.
    """

    def __init__(
        self,
        max_connections: int = 3
    ):
        self._semaphore = (
            threading.Semaphore(
                max_connections
            )
        )

        self._lock = (
            threading.Lock()
        )

        self.max_connections = (
            max_connections
        )

        self.active_connections = 0
        self.total_served = 0
        self.peak_connections = 0

    def acquire_connection(
        self,
        client_name: str
    ) -> None:
        """
        Отримання
        з'єднання.
        """

        print(
            f"[{client_name}] "
            f"Запит на "
            f"з'єднання..."
        )

        # Semaphore lock
        self._semaphore.acquire()

        with self._lock:

            self.active_connections += 1

            if (
                self.active_connections
                >
                self.peak_connections
            ):
                self.peak_connections = (
                    self.active_connections
                )

            print(
                f"[{client_name}] "
                f"Отримав "
                f"з'єднання "
                f"(активних: "
                f"{self.active_connections})"
            )

    def release_connection(
        self,
        client_name: str
    ) -> None:
        """
        Повернення
        з'єднання.
        """

        with self._lock:

            self.active_connections -= 1

            self.total_served += 1

            print(
                f"[{client_name}] "
                f"Звільнив "
                f"з'єднання "
                f"(активних: "
                f"{self.active_connections})"
            )

        self._semaphore.release()

    def get_stats(
        self
    ) -> dict:
        """
        Статистика
        пулу.
        """

        return {
            "max":
                self.max_connections,

            "active":
                self.active_connections,

            "total_served":
                self.total_served,

            "peak":
                self.peak_connections,
        }


def client_task(
    pool: ConnectionPool,
    client_name: str,
    ready_event:
    threading.Event
) -> None:
    """
    Клієнтський потік.
    """

    # Очікування
    # сигналу старту
    ready_event.wait()

    pool.acquire_connection(
        client_name
    )

    try:

        work_time = (
            random.uniform(
                0.5,
                2.0
            )
        )

        print(
            f"  "
            f"[{client_name}] "
            f"Працює "
            f"{work_time:.1f} "
            f"сек "
            f"(активних: "
            f"{pool.active_connections})"
        )

        time.sleep(
            work_time
        )

    finally:

        pool.release_connection(
            client_name
        )


def main():

    pool = (
        ConnectionPool(
            max_connections=3
        )
    )

    ready_event = (
        threading.Event()
    )

    num_clients = 10

    threads = []

    print(
        "=" * 60
    )

    print(
        "СТВОРЕННЯ "
        "КЛІЄНТІВ"
    )

    print(
        "=" * 60
    )

    # ==================
    # Створення потоків
    # ==================
    for i in range(
        num_clients
    ):

        thread = (
            threading.Thread(
                target=
                client_task,

                args=(
                    pool,
                    f"Client-{i:02d}",
                    ready_event
                )
            )
        )

        threads.append(
            thread
        )

        thread.start()

    # ==================
    # Coordinated Start
    # ==================
    time.sleep(0.5)

    print(
        "\n>>> Сервер "
        "готовий!"
    )

    print(
        ">>> Усі "
        "клієнти "
        "починають "
        "роботу.\n"
    )

    ready_event.set()

    # ==================
    # Очікування
    # ==================
    for thread in threads:
        thread.join()

    # ==================
    # Статистика
    # ==================
    stats = (
        pool.get_stats()
    )

    print(
        "\n" +
        "=" * 60
    )

    print(
        "СТАТИСТИКА "
        "ПУЛУ"
    )

    print(
        "=" * 60
    )

    print(
        f"Макс. "
        f"з'єднань: "
        f"{stats['max']}"
    )

    print(
        f"Активних: "
        f"{stats['active']}"
    )

    print(
        f"Обслуговано "
        f"клієнтів: "
        f"{stats['total_served']}"
    )

    print(
        f"Пікове "
        f"навантаження: "
        f"{stats['peak']}"
    )

    print(
        "\nПеревірка:"
    )

    print(
        f"Peak <= Max ? "
        f"{stats['peak'] <= stats['max']}"
    )


if __name__ == "__main__":
    main()