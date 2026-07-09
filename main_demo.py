# main_demo.py
# Общий запуск всех заданий

from task1_factorial import factorial
from task2_sum_list import sum_list_recursive
from task3_binary_search import binary_search
from task4_stack import Stack


def main():
    print("=" * 50)
    print("ДЕМОНСТРАЦИЯ ВСЕХ ЗАДАНИЙ")
    print("=" * 50)
    
    # Задание 1
    print("\n📌 ЗАДАНИЕ 1: Факториал")
    print("-" * 30)
    for n in [0, 1, 3, 5]:
        print(f"{n}! = {factorial(n)}")
    
    # Задание 2
    print("\n📌 ЗАДАНИЕ 2: Сумма списка")
    print("-" * 30)
    test_list = [1, 3, 5, 7, 9]
    print(f"Список: {test_list}")
    print(f"Сумма: {sum_list_recursive(test_list)}")
    
    # Задание 3
    print("\n📌 ЗАДАНИЕ 3: Бинарный поиск")
    print("-" * 30)
    sorted_data = [1, 4, 7, 10, 13, 16, 19]
    print(f"Массив: {sorted_data}")
    for target in [10, 7, 99]:
        idx = binary_search(sorted_data, target)
        if idx != -1:
            print(f"Элемент {target} → индекс {idx}")
        else:
            print(f"Элемент {target} → не найден")
    
    # Задание 4
    print("\n📌 ЗАДАНИЕ 4: Стек")
    print("-" * 30)
    s = Stack()
    print("Добавляем: A, B, C")
    for ch in ["A", "B", "C"]:
        s.push(ch)
    print(f"Стек: {s}")
    print(f"Вершина: {s.peek()}")
    print(f"Извлекаем: {s.pop()}")
    print(f"Стек после: {s}")
    
    print("\n" + "=" * 50)
    print("✅ ВСЕ ЗАДАНИЯ ВЫПОЛНЕНЫ")
    print("=" * 50)


if __name__ == "__main__":
    main()