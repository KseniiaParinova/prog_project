"""
Модуль с тестами для игры "Угадай число".
"""

import unittest
from typing import List
from guess_number import guess_number


class TestGuessNumber(unittest.TestCase):
    """Тестовый класс для проверки алгоритмов угадывания чисел."""
    
    def setUp(self) -> None:
        """Подготовка тестовых данных."""
        self.numbers: List[int] = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
        self.unsorted_numbers: List[int] = [5, 2, 8, 1, 9, 3, 7, 4, 6]
        self.large_numbers: List[int] = list(range(1, 101))
    
    def test_slow_search_basic(self) -> None:
        """Тест медленного поиска на базовых случаях."""
        result: int
        attempts: int
        result, attempts = guess_number(5, self.numbers, 'slow')
        self.assertEqual(result, 5)
        self.assertEqual(attempts, 5)
    
    def test_slow_search_first_element(self) -> None:
        """Тест поиска первого элемента медленным алгоритмом."""
        result: int
        attempts: int
        result, attempts = guess_number(1, self.numbers, 'slow')
        self.assertEqual(result, 1)
        self.assertEqual(attempts, 1)
    
    def test_slow_search_last_element(self) -> None:
        """Тест поиска последнего элемента медленным алгоритмом."""
        result: int
        attempts: int
        result, attempts = guess_number(10, self.numbers, 'slow')
        self.assertEqual(result, 10)
        self.assertEqual(attempts, 10)
    
    def test_binary_search_basic(self) -> None:
        """Тест бинарного поиска на базовых случаях."""
        result: int
        attempts: int
        result, attempts = guess_number(5, self.numbers, 'binary')
        self.assertEqual(result, 5)
        self.assertLess(attempts, 5)
    
    def test_binary_search_efficiency(self) -> None:
        """Тест эффективности бинарного поиска."""
        result: int
        attempts: int
        result, attempts = guess_number(42, self.large_numbers, 'binary')
        self.assertEqual(result, 42)
        self.assertLess(attempts, 10)
    
    def test_unsorted_list_slow(self) -> None:
        """Тест медленного поиска на неотсортированном списке."""
        result, attempts = guess_number(8, self.unsorted_numbers, 'slow')
        self.assertEqual(result, 8)
        self.assertEqual(attempts, 3)
    
    def test_unsorted_list_binary(self) -> None:
        """Тест бинарного поиска на неотсортированном списке."""
        result, attempts = guess_number(8, self.unsorted_numbers, 'binary')
        self.assertEqual(result, 8)
    
    def test_error_when_number_missing(self) -> None:
        """Тест обработки ошибки при отсутствии числа в списке."""
        with self.assertRaises(ValueError):
            guess_number(20, self.numbers, 'slow')
        
        with self.assertRaises(ValueError):
            guess_number(20, self.numbers, 'binary')
    
    def test_error_wrong_algorithm(self) -> None:
        """Тест обработки ошибки при неверном алгоритме."""
        with self.assertRaises(ValueError):
            guess_number(5, self.numbers, 'fast')
        
        with self.assertRaises(ValueError):
            guess_number(5, self.numbers, 'quick')
    
    def test_performance_comparison(self) -> None:
        """Сравнение производительности алгоритмов."""
        target: int = 73
        numbers: List[int] = list(range(1, 1001))
        
        _, slow_attempts = guess_number(target, numbers, 'slow')
        _, binary_attempts = guess_number(target, numbers, 'binary')
        
        self.assertLess(binary_attempts, slow_attempts)
        self.assertEqual(slow_attempts, target)
    
    def test_empty_list_error(self) -> None:
        """Тест обработки пустого списка."""
        with self.assertRaises(ValueError):
            guess_number(5, [], 'slow')
    
    def test_single_element_list(self) -> None:
        """Тест со списком из одного элемента."""
        single_list: List[int] = [42]
        
        result, attempts = guess_number(42, single_list, 'slow')
        self.assertEqual(result, 42)
        self.assertEqual(attempts, 1)
        
        result, attempts = guess_number(42, single_list, 'binary')
        self.assertEqual(result, 42)
        self.assertEqual(attempts, 1)
    
    def test_negative_numbers(self) -> None:
        """Тест с отрицательными числами."""
        negative_numbers: List[int] = [-10, -5, 0, 5, 10]
        
        result, attempts = guess_number(-5, negative_numbers, 'binary')
        self.assertEqual(result, -5)
        
        result, attempts = guess_number(0, negative_numbers, 'slow')
        self.assertEqual(result, 0)
    
    def test_duplicate_numbers(self) -> None:
        """Тест с повторяющимися числами."""
        duplicate_numbers: List[int] = [1, 2, 2, 3, 3, 3, 4, 5]
        result, attempts = guess_number(3, duplicate_numbers, 'slow')
        self.assertEqual(result, 3)


def run_tests() -> None:
    """
    Функция для запуска всех тестов с подробным выводом.
    """
    loader = unittest.TestLoader()
    suite = loader.loadTestsFromTestCase(TestGuessNumber)
    runner = unittest.TextTestRunner(verbosity=2)
    runner.run(suite)


if __name__ == "__main__":
    print("\n" + "="*50)
    print("ЗАПУСК ТЕСТОВ ДЛЯ ИГРЫ 'УГАДАЙ ЧИСЛО'")
    print("="*50 + "\n")
    
    run_tests()