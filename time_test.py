import time
import unittest


# Функция для измерения времени выполнения другой функции
def measure_time(func, *args, **kwargs):
    start_time = time.perf_counter()
    result = func(*args, **kwargs)
    end_time = time.perf_counter()

    execution_time = end_time - start_time
    return result, execution_time



def slow_sum(a, b):
    time.sleep(0.1)
    return a + b


# Тесты
class TestMeasureTime(unittest.TestCase):

    def test_result(self):
        result, exec_time = measure_time(slow_sum, 2, 3)
        self.assertEqual(result, 5)

    def test_time_positive(self):
        result, exec_time = measure_time(slow_sum, 2, 3)
        self.assertGreater(exec_time, 0)

    def test_time_with_delay(self):
        result, exec_time = measure_time(slow_sum, 2, 3)
        self.assertGreaterEqual(exec_time, 0.1)


# Запуск тестов
if __name__ == "__main__":
    result, exec_time = measure_time(slow_sum, 5, 7)
    print(f"Результат: {result}")
    print(f"Час виконання: {exec_time:.6f} секунд")

    unittest.main()