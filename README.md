# Практична робота №4

## Розробка мультипоточних додатків з використанням синхронізації для управління конкуренцією в Python

### Опис

У цьому репозиторії міститься виконання практичної роботи №4 з дисципліни Python.

Тема роботи:

**«Розробка мультипоточних додатків з використанням синхронізації для управління конкуренцією в Python»**

У роботі реалізовано:

* багатопоточність (`threading`);
* багатопроцесність (`multiprocessing`);
* синхронізацію через:

  * `Lock`
  * `Semaphore`
  * `Event`
  * `Queue`
* високорівневий паралелізм через:

  * `ThreadPoolExecutor`
  * `ProcessPoolExecutor`
* race condition;
* deadlock detection;
* producer-consumer pattern;
* benchmark послідовного та паралельного виконання.

---

## Структура проєкту

```text
PR4_Python_Concurrency/
│── practical_04_task_1_1.py
│── practical_04_task_1_2.py
│── practical_04_task_2_1.py
│── practical_04_task_2_2.py
│── practical_04_task_3_1.py
│── practical_04_task_3_2.py
│── requirements.txt
│── README.md
```

---

## Запуск файлів

### Завдання 1.1 — threading

```bash
python practical_04_task_1_1.py
```

### Завдання 1.2 — multiprocessing

```bash
python practical_04_task_1_2.py
```

### Завдання 2.1 — Race Condition + Lock

```bash
python practical_04_task_2_1.py
```

### Завдання 2.2 — Semaphore + Event

```bash
python practical_04_task_2_2.py
```

### Завдання 3.1 — concurrent.futures

```bash
python practical_04_task_3_1.py
```

### Завдання 3.2 — Producer-Consumer + Deadlock

```bash
python practical_04_task_3_2.py
```

---

## Реалізований функціонал

### Завдання 1.1

* `threading.Thread`;
* демон-потік `MonitorThread`;
* `threading.Event`;
* `threading.active_count()`;
* вимірювання прискорення.

### Завдання 1.2

* `multiprocessing.Pool`;
* `pool.starmap()`;
* `os.getpid()`;
* CPU-bound benchmark.

### Завдання 2.1

* race condition;
* `threading.Lock`;
* mutex synchronization;
* порівняння safe / unsafe.

### Завдання 2.2

* `threading.Semaphore`;
* `threading.Event`;
* connection pool;
* статистика навантаження.

### Завдання 3.1

* `ThreadPoolExecutor`;
* `ProcessPoolExecutor`;
* `executor.map()`;
* `executor.submit()`;
* `future.result()`;
* `as_completed()`.

### Завдання 3.2

* producer-consumer pattern;
* `queue.Queue`;
* deadlock detection;
* safe lock ordering.

---

## Вимоги

* Python 3.x

---

## Автор

**Ратушний Максим**
