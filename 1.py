from typing import List, Union

def multiply(items: List[Union[int, float]], factor: float = 2) -> List[Union[int, float]]:
    result = []
    for x in items:
        result.append(x * factor)
    return result

def multiply_lambda(items: List[Union[int, float]], factor: float = 2) -> List[Union[int, float]]:
    return list(map(lambda x: x * factor, items))

input_str = input("введите список чисел через пробел: ")
numbers = [float(x) for x in input_str.split()]

factor_input = input("введите множитель (по умолчанию 2): ")
factor = float(factor_input) if factor_input.strip() != "" else 2

res1 = multiply(numbers, factor)
res2 = multiply_lambda(numbers, factor)

print("результат (функция):", res1)
print("результат (лямбда):", res2)
