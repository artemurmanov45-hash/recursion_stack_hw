# task1_factorial.py
# Рекурсивное вычисление факториала

def factorial(n: int) -> int:
    """
    Рекурсивно вычисляет факториал числа n.
    Базовый случай: n = 0 или n = 1 → возвращает 1.
    """
    if n < 0:
        raise ValueError("Факториал определён только для неотрицательных чисел")
    
    # БАЗОВЫЙ СЛУЧАЙ (остановка рекурсии)
    if n == 0 or n == 1:
        return 1
    
    # РЕКУРСИВНЫЙ ШАГ
    return n * factorial(n - 1)


# ДЕМОНСТРАЦИЯ РАБОТЫ (запускается только при прямом запуске файла)
if __name__ == "__main__":
    print("=== ФАКТОРИАЛ ===")
    for i in range(0, 7):
        print(f"{i}! = {factorial(i)}")
    
    # Проверка обработки ошибки
    try:
        print(factorial(-5))
    except ValueError as e:
        print(f"Ошибка: {e}")