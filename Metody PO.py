
# ВАРИАНТ 1 (Задание 1)
x = input("Введите число от 1 до 9: ")

if x.isdigit():
    x = int(x)
    if 1 <= x <= 3:
        s = input("Введите строку: ")
        n = int(input("Введите число повторов строки: "))
        for i in range(n):
            print(s)
    elif 4 <= x <= 6:
        m = int(input("Введите степень: "))
        result = x ** m
        print("Результат:", result)
    elif 7 <= x <= 9:
        for i in range(10):
            x += 1
            print(x)
    else:
        print("Ошибка ввода")
else:
    print("Ошибка ввода")

"""

# ВАРИАНТ 2 (Задание 2)
print("Общество в начале XXI века")
age = input("Введите ваш возраст: ")

if age.isdigit():
    age = int(age)
    if 0 <= age < 7:
        print("Вам в детский сад")
    elif 7 <= age < 18:
        print("Вам в школу")
    elif 18 <= age < 25:
        print("Вам в профессиональное учебное заведение")
    elif 25 <= age < 60:
        print("Вам на работу")
    elif 60 <= age <= 120:
        print("Вам предоставляется выбор")
    else:
        for i in range(5):
            print("Ошибка! Это программа для людей!")
else:
    for i in range(5):
        print("Ошибка! Это программа для людей!")
"""