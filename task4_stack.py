# task4_stack.py
# Реализация стека с основными операциями

class Stack:
    """
    Класс Stack реализует стек на основе списка.
    Операции: push, pop, peek, is_empty.
    """
    
    def __init__(self):
        """Инициализация пустого стека."""
        self._items = []  # защищённый атрибут (внутреннее хранилище)
    
    def push(self, item):
        """
        Добавляет элемент на вершину стека.
        Время: O(1)
        """
        self._items.append(item)
    
    def pop(self):
        """
        Удаляет и возвращает элемент с вершины стека.
        Если стек пуст, выбрасывает исключение IndexError.
        Время: O(1)
        """
        if self.is_empty():
            raise IndexError("Попытка извлечь элемент из пустого стека")
        return self._items.pop()
    
    def peek(self):
        """
        Возвращает элемент на вершине стека без удаления.
        Если стек пуст, выбрасывает исключение IndexError.
        Время: O(1)
        """
        if self.is_empty():
            raise IndexError("Попытка обратиться к вершине пустого стека")
        return self._items[-1]
    
    def is_empty(self) -> bool:
        """
        Проверяет, пуст ли стек.
        Возвращает True, если стек пуст, иначе False.
        Время: O(1)
        """
        return len(self._items) == 0
    
    def size(self) -> int:
        """
        Возвращает количество элементов в стеке.
        Время: O(1)
        """
        return len(self._items)
    
    def __str__(self) -> str:
        """
        Строковое представление стека (для удобного вывода).
        Вершина стека находится справа.
        """
        return f"Stack({self._items})"
    
    def __repr__(self) -> str:
        """Представление для разработчиков."""
        return self.__str__()


# ДЕМОНСТРАЦИЯ РАБОТЫ
if __name__ == "__main__":
    print("=== КЛАСС STACK ===\n")
    
    # 1. Создаём стек
    stack = Stack()
    print(f"1. Создан пустой стек: {stack}")
    print(f"   Пуст? {stack.is_empty()}")  # True
    print(f"   Размер: {stack.size()}")    # 0
    print()
    
    # 2. Добавляем элементы
    print("2. Добавляем элементы:")
    for val in [10, 20, 30, 40]:
        stack.push(val)
        print(f"   push({val}) → {stack}")
    print()
    
    # 3. Смотрим на вершину
    print(f"3. Вершина стека (peek): {stack.peek()}")
    print(f"   Размер стека: {stack.size()}")
    print(f"   Пуст? {stack.is_empty()}")  # False
    print()
    
    # 4. Извлекаем элементы
    print("4. Извлекаем элементы (pop):")
    while not stack.is_empty():
        removed = stack.pop()
        print(f"   pop() → {removed}, стек: {stack}")
    print()
    
    # 5. Проверка обработки ошибок
    print("5. Проверка обработки ошибок:")
    try:
        stack.pop()
    except IndexError as e:
        print(f"   ❌ Ошибка при pop(): {e}")
    
    try:
        stack.peek()
    except IndexError as e:
        print(f"   ❌ Ошибка при peek(): {e}")
    print()
    
    # 6. Дополнительный пример со строками
    print("6. Пример со строками:")
    string_stack = Stack()
    for char in ["A", "B", "C", "D"]:
        string_stack.push(char)
    print(f"   Стек: {string_stack}")
    print(f"   Вершина: {string_stack.peek()}")
    print(f"   Извлекаем: {string_stack.pop()}")
    print(f"   После извлечения: {string_stack}")