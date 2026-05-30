# practical_04_task_1_1.py
# Створення та
# керування потоками
# в Python

import threading
import time


def download_simulation(
    file_name: str,
    size_mb: float
) -> dict:
    """
    Імітація
    завантаження файлу.

    Args:
        file_name:
            Назва файлу.

        size_mb:
            Розмір файлу.

    Returns:
        Інформація
        про файл.
    """

    thread_name = (
        threading
        .current_thread()
        .name
    )

    print(
        f"[{thread_name}] "
        f"Початок "
        f"завантаження "
        f"'{file_name}' "
        f"({size_mb} MB)"
    )

    # Імітація
    # I/O-bound задачі
    time.sleep(
        size_mb * 0.5
    )

    print(
        f"[{thread_name}] "
        f"Завершено "
        f"'{file_name}'"
    )

    return {
        "file":
            file_name,

        "size":
            size_mb,

        "thread":
            thread_name
    }


class MonitorThread(
    threading.Thread
):
    """
    Демон-потік
    моніторингу.
    """

    def __init__(
        self,
        interval: float = 1.0
    ):
        super().__init__(
            name="Monitor",
            daemon=True
        )

        self.interval = (
            interval
        )

        self._stop_event = (
            threading.Event()
        )

    def run(self):
        """
        Моніторинг
        активних потоків.
        """

        while not (
            self._stop_event
            .is_set()
        ):

            print(
                f"[MONITOR] "
                f"Активних "
                f"потоків: "
                f"{threading.active_count()}"
            )

            time.sleep(
                self.interval
            )

    def stop(self):
        """
        Зупинка
        монітора.
        """

        self._stop_event.set()


def sequential_download(
    files
):
    """
    Послідовне
    виконання.
    """

    start = (
        time.perf_counter()
    )

    for (
        file_name,
        size
    ) in files:

        download_simulation(
            file_name,
            size
        )

    return (
        time.perf_counter()
        - start
    )


def main():

    files = [
        ("data.csv", 2.5),
        ("report.pdf", 1.0),
        ("image.png", 0.5),
        ("archive.zip", 4.0),
        ("log.txt", 0.3),
    ]

    print(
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
    # MonitorThread
    # ==================
    monitor = (
        MonitorThread(
            interval=0.5
        )
    )

    monitor.start()

    # ==================
    # Створення потоків
    # ==================
    threads = []

    for (
        file_name,
        size
    ) in files:

        thread = (
            threading.Thread(
                target=
                download_simulation,

                args=(
                    file_name,
                    size
                ),

                name=
                f"Downloader-"
                f"{file_name}"
            )
        )

        threads.append(
            thread
        )

    # ==================
    # Паралельний запуск
    # ==================
    start = (
        time.perf_counter()
    )

    for thread in threads:
        thread.start()

    for thread in threads:
        thread.join()

    elapsed = (
        time.perf_counter()
        - start
    )

    print(
        f"\nУсі файли "
        f"завантажено "
        f"за "
        f"{elapsed:.2f} сек"
    )

    # ==================
    # Stop monitor
    # ==================
    monitor.stop()

    # ==================
    # Послідовне
    # виконання
    # ==================
    print(
        "\n" +
        "=" * 60
    )

    print(
        "ПОСЛІДОВНЕ "
        "ВИКОНАННЯ"
    )

    print(
        "=" * 60
    )

    sequential_time = (
        sequential_download(
            files
        )
    )

    print(
        f"\nПослідовно: "
        f"{sequential_time:.2f} сек"
    )

    print(
        f"Паралельно: "
        f"{elapsed:.2f} сек"
    )

    print(
        f"Прискорення: "
        f"{sequential_time / elapsed:.2f}x"
    )


if __name__ == "__main__":
    main()