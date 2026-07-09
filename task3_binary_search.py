# task3_binary_search.py
# Рекурсивный бинарный поиск в отсортированном списке

def binary_search_recursive(arr: list, target: int, left: int, right: int) -> int:
    """
    Внутренняя рекурсивная функция бинарного поиска.
    Возвращает индекс элемента или -1, если не найден.
    """
    # БАЗОВЫЙ СЛУЧАЙ: интервал пуст → элемент отсутствует
    if left > right:
        return -1
    
    # Находим середину
    mid = (left + right) // 2
    
    # БАЗОВЫЙ СЛУЧАЙ: нашли элемент
    if arr[mid] == target:
        return mid
    
    # РЕКУРСИВНЫЕ ШАГИ
    if target < arr[mid]:
        # Ищем в левой половине
        return binary_search_recursive(arr, target, left, mid - 1)
    else:
        # Ищем в правой половине
        return binary_search_recursive(arr, target, mid + 1, right)


# Удобная функция-обёртка (чтобы не передавать left и right каждый раз)
def binary_search(arr: list, target: int) -> int:
    """
    Выполняет бинарный поиск в отсортированном списке.
    Возвращает индекс найденного элемента или -1.
    """
    if not arr:  # если список пустой
        return -1
    return binary_search_recursive(arr, target, 0, len(arr) - 1)


# ДЕМОНСТРАЦИЯ РАБОТЫ
if __name__ == "__main__":
    print("=== БИНАРНЫЙ ПОИСК ===")
    
    # Отсортированный список для поиска
    sorted_list = [2, 5, 8, 12, 16, 23, 38, 45, 56, 72, 91]
    print(f"Массив: {sorted_list}")
    print()
    
    # Тестовые случаи
    test_cases = [
        23,   # есть в середине
        5,    # есть в начале
        91,   # есть в конце
        2,    # есть в самом начале
        100,  # нет (больше максимума)
        0,    # нет (меньше минимума)
        50    # нет (между элементами)
    ]
    
    for val in test_cases:
        idx = binary_search(sorted_list, val)
        if idx != -1:
            print(f"✅ Элемент {val} найден на индексе {idx}")
        else:
            print(f"❌ Элемент {val} не найден")
    
    # Проверка на пустом списке
    print("\nПроверка на пустом списке:")
    print(f"Поиск 5 в []: {binary_search([], 5)}")  # должно быть -1