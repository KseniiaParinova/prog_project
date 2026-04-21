"""
Модуль для игры "Угадай число" с двумя алгоритмами угадывания.
"""

import datetime
from typing import List, Tuple


def slow_search(target: int, numbers: List[int]) -> Tuple[int, int]:
    """
    Медленный алгоритм угадывания - последовательный перебор.
    
    Args:
        target: Число для угадывания
        numbers: Список чисел для поиска
    
    Returns:
        Кортеж (угаданное_число, количество_попыток)
    """
    attempts: int = 0
    for num in numbers:
        attempts += 1
        if num == target:
            return num, attempts
    return -1, attempts


def binary_search(target: int, numbers: List[int]) -> Tuple[int, int]:
    """
    Бинарный поиск для быстрого угадывания.
    
    Args:
        target: Число для угадывания
        numbers: Отсортированный список чисел
    
    Returns:
        Кортеж (угаданное_число, количество_попыток)
    """
    left: int = 0
    right: int = len(numbers) - 1
    attempts: int = 0
    
    while left <= right:
        attempts += 1
        mid: int = (left + right) // 2
        guess: int = numbers[mid]
        
        if guess == target:
            return guess, attempts
        elif guess < target:
            left = mid + 1
        else:
            right = mid - 1
    
    return -1, attempts


def guess_number(target: int, numbers: List[int], algorithm: str) -> Tuple[int, int]:
    """
    Основная функция для угадывания числа.
    
    Args:
        target: Загаданное число
        numbers: Список чисел (будет отсортирован для бинарного поиска)
        algorithm: 'slow' или 'binary'
    
    Returns:
        Кортеж (угаданное_число, количество_попыток)
    
    Raises:
        ValueError: Если число не найдено в списке или указан неверный алгоритм
    """
    if target not in numbers:
        raise ValueError(f"Число {target} не найдено в списке")
    
    if algorithm == 'slow':
        return slow_search(target, numbers)
    elif algorithm == 'binary':
        sorted_numbers: List[int] = sorted(numbers)
        return binary_search(target, sorted_numbers)
    else:
        raise ValueError("Алгоритм должен быть 'slow' или 'binary'")


def save_attempts_to_file(target: int, attempts: int, algorithm: str, numbers: List[int]) -> None:
    """
    Сохраняет информацию о попытках в файл.
    
    Args:
        target: Загаданное число
        attempts: Количество попыток
        algorithm: Используемый алгоритм
        numbers: Список чисел для поиска
    """
    with open("guess_number_log.txt", "a", encoding="utf-8") as file:
        timestamp: str = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        file.write(f"[{timestamp}] Список: {numbers}, ")
        file.write(f"Число: {target}, Алгоритм: {algorithm}, Попыток: {attempts}\n")


def input_numbers_list() -> List[int]:
    """
    Функция для ввода списка чисел с клавиатуры.
    Сортирует список после ввода.
    
    Returns:
        Отсортированный список введённых чисел
    
    Raises:
        ValueError: Если список пуст
    """
    print("Введите числа через пробел (например: 10 5 8 3 1): ")
    input_str: str = input().strip()
    
    numbers: List[int] = []
    for num_str in input_str.split():
        try:
            numbers.append(int(num_str))
        except ValueError:
            print(f"Предупреждение: '{num_str}' не является числом и будет пропущено")
    
    if not numbers:
        raise ValueError("Список не может быть пустым")
    
    numbers.sort()
    print(f"Отсортированный список: {numbers}")
    
    return numbers


def main() -> None:
    """
    Главная функция для ввода данных и запуска угадывания.
    """
    print("\n=== ПРОГРАММА УГАДАЙ ЧИСЛО ===\n")
    
    try:
        # Ввод списка чисел
        numbers: List[int] = input_numbers_list()
        
        # Ввод загаданного числа
        print(f"\nСписок чисел: {numbers}")
        target: int = int(input("Загадайте число из списка: "))
        
        if target not in numbers:
            print(f"Ошибка: число {target} отсутствует в списке")
            return
        
        # Выбор алгоритма
        print("\nВыберите алгоритм угадывания:")
        print("1 - Медленный перебор (последовательный поиск)")
        print("2 - Бинарный поиск (быстрый поиск)")
        
        algorithm_choice: str = input("Ваш выбор (1 или 2): ")
        
        # Определяем алгоритм
        if algorithm_choice == '1':
            algorithm: str = 'slow'
            algorithm_name: str = "медленный перебор"
        elif algorithm_choice == '2':
            algorithm = 'binary'
            algorithm_name = "бинарный поиск"
        else:
            print("Ошибка: выбор должен быть 1 или 2")
            return
        
        print(f"\nИспользуемый алгоритм: {algorithm_name}")
        print("Алгоритм начинает угадывание...")
        
        # Угадывание
        result: int
        attempts: int
        result, attempts = guess_number(target, numbers, algorithm)
        
        print(f"\nРезультат угадывания: {result}")
        print(f"Количество попыток: {attempts}")
        
        # Сохраняем результат в файл
        save_attempts_to_file(target, attempts, algorithm, numbers)
        print(f"\nРезультат сохранён в файл 'guess_number_log.txt'")
        
    except ValueError as e:
        print(f"Ошибка: {e}")
    except KeyboardInterrupt:
        print("\nПрограмма прервана пользователем.")


if __name__ == "__main__":
    main()