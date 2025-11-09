seat_number = int(input("Введите номер места (1-54): "))

if seat_number < 1 or seat_number > 54:
    print("Ошибка: номер места должен быть от 1 до 54")
else:
    if seat_number >= 37:
        if seat_number % 2 == 0:
            print("Боковое верхнее место")
        else:
            print("Боковое нижнее место")
    else:
        if seat_number % 6 == 1 or seat_number % 6 == 2:
            print("Нижнее место в купе")
        elif seat_number % 6 == 3 or seat_number % 6 == 4:
            print("Верхнее место в купе")
        elif seat_number % 6 == 5:
            print("Нижнее место в купе")
        else:
            print("Верхнее место в купе")