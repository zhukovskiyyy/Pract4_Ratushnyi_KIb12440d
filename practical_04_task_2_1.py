# practical_04_task_2_1.py
# Race Condition
# та захист через Lock

import threading
import time
import random


DEPOSIT_AMOUNT = 50.0
WITHDRAW_AMOUNT = 50.0


class BankAccount:
    """
    Небезпечний
    банківський рахунок
    без синхронізації.
    """

    def __init__(
        self,
        balance: float = 0.0
    ):
        self.balance = (
            balance
        )

        self.transaction_count = 0

    def deposit(
        self,
        amount: float
    ) -> None:
        """
        Поповнення.
        """

        current = (
            self.balance
        )

        time.sleep(
            random.uniform(
                0.0001,
                0.001
            )
        )

        self.balance = (
            current
            + amount
        )

        self.transaction_count += 1

    def withdraw(
        self,
        amount: float
    ) -> bool:
        """
        Зняття коштів.
        """

        current = (
            self.balance
        )

        time.sleep(
            random.uniform(
                0.0001,
                0.001
            )
        )

        if current >= amount:

            self.balance = (
                current
                - amount
            )

            self.transaction_count += 1

            return True

        return False


class SafeBankAccount:
    """
    Безпечний рахунок
    із Lock.
    """

    def __init__(
        self,
        balance: float = 0.0
    ):
        self.balance = (
            balance
        )

        self.transaction_count = 0

        self._lock = (
            threading.Lock()
        )

    def deposit(
        self,
        amount: float
    ) -> None:
        """
        Поповнення
        з Lock.
        """

        with self._lock:

            current = (
                self.balance
            )

            time.sleep(
                random.uniform(
                    0.0001,
                    0.001
                )
            )

            self.balance = (
                current
                + amount
            )

            self.transaction_count += 1

    def withdraw(
        self,
        amount: float
    ) -> bool:
        """
        Зняття
        з Lock.
        """

        with self._lock:

            current = (
                self.balance
            )

            time.sleep(
                random.uniform(
                    0.0001,
                    0.001
                )
            )

            if (
                current
                >= amount
            ):

                self.balance = (
                    current
                    - amount
                )

                self.transaction_count += 1

                return True

            return False


def deposit_worker(
    account,
    count: int
):
    """
    Серія поповнень.
    """

    for _ in range(count):

        account.deposit(
            DEPOSIT_AMOUNT
        )


def withdraw_worker(
    account,
    count: int
):
    """
    Серія зняттів.
    """

    for _ in range(count):

        account.withdraw(
            WITHDRAW_AMOUNT
        )


def run_transactions(
    account,
    num_deposits: int,
    num_withdrawals: int
):
    """
    Запуск потоків
    транзакцій.
    """

    threads = []

    # 5 потоків deposit
    for _ in range(5):

        thread = (
            threading.Thread(
                target=
                deposit_worker,

                args=(
                    account,
                    num_deposits // 5
                )
            )
        )

        threads.append(
            thread
        )

    # 5 потоків withdraw
    for _ in range(5):

        thread = (
            threading.Thread(
                target=
                withdraw_worker,

                args=(
                    account,
                    num_withdrawals // 5
                )
            )
        )

        threads.append(
            thread
        )

    for thread in threads:
        thread.start()

    for thread in threads:
        thread.join()


def main():

    initial_balance = (
        1000.0
    )

    num_deposits = 100
    num_withdrawals = 100

    expected_balance = (
        initial_balance
        +
        num_deposits
        * DEPOSIT_AMOUNT
        -
        num_withdrawals
        * WITHDRAW_AMOUNT
    )

    print(
        "=" * 60
    )

    print(
        "ТЕСТ БЕЗ "
        "СИНХРОНІЗАЦІЇ"
    )

    print(
        "=" * 60
    )

    unsafe_account = (
        BankAccount(
            initial_balance
        )
    )

    run_transactions(
        unsafe_account,
        num_deposits,
        num_withdrawals
    )

    print(
        f"Очікуваний "
        f"баланс: "
        f"{expected_balance:.2f}"
    )

    print(
        f"Фактичний "
        f"баланс: "
        f"{unsafe_account.balance:.2f}"
    )

    print(
        f"Транзакцій: "
        f"{unsafe_account.transaction_count}"
    )

    print(
        f"Коректно? "
        f"{unsafe_account.balance == expected_balance}"
    )

    print(
        "\n" +
        "=" * 60
    )

    print(
        "ТЕСТ "
        "ІЗ LOCK"
    )

    print(
        "=" * 60
    )

    safe_account = (
        SafeBankAccount(
            initial_balance
        )
    )

    run_transactions(
        safe_account,
        num_deposits,
        num_withdrawals
    )

    print(
        f"Очікуваний "
        f"баланс: "
        f"{expected_balance:.2f}"
    )

    print(
        f"Фактичний "
        f"баланс: "
        f"{safe_account.balance:.2f}"
    )

    print(
        f"Транзакцій: "
        f"{safe_account.transaction_count}"
    )

    print(
        f"Коректно? "
        f"{safe_account.balance == expected_balance}"
    )


if __name__ == "__main__":
    main()