""" Дачник-землемер - консольная программа для расчета периметра, площади 
    и стоимости земельного участка
"""

import math

def identify_shape(a, b, c, d):
    """Определяет тип участка на основе длин сторон с допущениями."""
    # Учитываем погрешность измерений (1%)
    tolerance = 0.01
    if abs(a - c) <= a * tolerance and abs(b - d) <= b * tolerance:
        # Противоположные стороны примерно равны — считаем прямоугольником
        return "прямоугольник"
    elif abs(a - b) <= a * tolerance and abs(a - c) <= a * tolerance and abs(a - d) <= a * tolerance:
        # Все стороны примерно равны — считаем квадратом
        return "квадрат"
    else:
        # В остальных случаях считаем форму неопределённой
        return None

def calculate_rectangle_area_and_diagonals(a, b):
    """Вычисляет площадь и диагонали для прямоугольника."""
    area = a * b
    diagonal = math.sqrt(a**2 + b**2)
    return area, diagonal, diagonal

def main():
    print("=== Дачный землемер ===")
    try:
        a = float(input("Введите длину первой стороны (м): "))
        b = float(input("Введите длину второй стороны (м): "))
        c = float(input("Введите длину третьей стороны (м): "))
        d = float(input("Введите длину четвёртой стороны (м): "))

        if a <= 0 or b <= 0 or c <= 0 or d <= 0:
            print("Ошибка: длины сторон должны быть положительными числами.")
            return

        perimeter = a + b + c + d
        shape = identify_shape(a, b, c, d)

        print(f"\n--- Расчётная статистика ---")
        if shape is None:
            print("Тип участка: не определён (недостаточно данных)")
            print(f"Периметр участка: {perimeter:.2f} м")
            print("Площадь участка и диагонали не могут быть определены без дополнительных данных (углов или диагоналей).")
            print("Расчёт стоимости невозможен.")
            print('\nСОВЕТ: для упрощённого расчёта можно скорректировать длины сторон так, чтобы участок соответствовал простой геометрической фигуре — например, прямоугольнику или квадрату. Для точных расчётов участка сложной формы необходимы данные об углах или диагоналях.')

            return
        else:
            print(f"Тип участка: {shape}")
            print(f"Периметр участка: {perimeter:.2f} м")

        area = None
        diagonal1 = None
        diagonal2 = None

        if shape == "прямоугольник":
            # Считаем, что a и c — длина, b и d — ширина
            area, diagonal1, diagonal2 = calculate_rectangle_area_and_diagonals(a, b)
            print(f"Площадь участка: {area:.2f} кв. м")
            print(f"Длина диагоналей: {diagonal1:.2f} м и {diagonal2:.2f} м")
        elif shape == "квадрат":
            area = a ** 2
            diagonal1 = diagonal2 = math.sqrt(2) * a
            print(f"Площадь участка: {area:.2f} кв. м")
            print(f"Длина диагоналей: {diagonal1:.2f} м и {diagonal2:.2f} м")

        # Расчёт стоимости
        print("\n--- Расчёт стоимости ---")
        print("Выберите вариант ввода:")
        print("1 — Общая стоимость участка")
        print("2 — Цена за сотку")
        print("3 — Цена за кв. м")
        choice = input("Ваш выбор (1/2/3): ")

        price_per_sqm = None
        price_per_sotka = None
        total_price = None

        if choice == "1":
            total_price = float(input("Введите общую стоимость участка (руб.): "))
            price_per_sqm = total_price / area
            price_per_sotka = price_per_sqm * 100
        elif choice == "2":
            price_per_sotka = float(input("Введите цену за сотку (руб.): "))
            price_per_sqm = price_per_sotka / 100
            total_price = price_per_sqm * area
        elif choice == "3":
            price_per_sqm = float(input("Введите цену за кв. м (руб.): "))
            price_per_sotka = price_per_sqm * 100
            total_price = price_per_sqm * area
        else:
            print("Неверный выбор.")
            return

        print(f"Общая стоимость участка: {total_price:.2f} руб.")
        print(f"Цена за кв. м: {price_per_sqm:.2f} руб.")
        print(f"Цена за сотку: {price_per_sotka:.2f} руб.")

    except ValueError:
        print("Ошибка: введите числовые значения.")
    except Exception as e:
        print(f"Произошла ошибка: {e}")

if __name__ == "__main__":
    main()
