import math

# 8 арифметических функций с проверками
def add(a, b): return a + b
def sub(a, b): return a - b
def mul(a, b): return a * b
def div(a, b):
    if b == 0:
        raise ValueError("это ноль и на него делить нельзя..")
    return a / b
def pow_(a, b): return a ** b
def fact(n):
    if not isinstance(n, int) or n < 0:
        raise ValueError("факториал доступен только для целых неотрицательных чисел")
    return 1 if n == 0 else n * fact(n-1)
def sqrt_(x):
    if x < 0:
        raise ValueError("квадратный корень из отрицательного числа")
    return math.sqrt(x)
def mod(a, b):
    if b == 0:
        raise ValueError("остаток от деления на ноль")
    return a % b

ops = {
    "1": ("сложение", add, 2),
    "2": ("вычитание", sub, 2),
    "3": ("умножение", mul, 2),
    "4": ("деление", div, 2),
    "5": ("степень", pow_, 2),
    "6": ("факториал", fact, 1),
    "7": ("корень", sqrt_, 1),
    "8": ("остаток", mod, 2),
}

# циклы
while True:
    print("\nДоступные операции:")
    for key, (name, _, _) in ops.items():
        print(f"  {key}. {name}")
    print("  введите exit для выхода")

    choice = input("выберите номер операции или exit: ").strip()
    if choice.lower() == "exit":
        print("выход из калькулятора.")
        break

    if choice not in ops:
        print("неверный номер")
        continue

    name, func, arity = ops[choice]
    try:
        if arity == 1:
            if name == "факториал":
                x = int(input("введите целое число: "))
            else:
                x = float(input("введите число: "))
            result = func(x)
        else:
            x = float(input("введите первое число: "))
            y = float(input("введите второе число: "))
            result = func(x, y)
        print(">>>", result)
    except ValueError as e:
        print("ошибка:", e)
