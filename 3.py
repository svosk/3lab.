from typing import Union, List, Dict, Any

def process_arguments(mode: str, extract_numbers: bool, *args: Any, **kwargs: Any) -> Union[List[int], str]:

    collected_numbers: List[int] = []  # для целых чисел
    collected_string: str = ""          # для накопления результата

    if mode == "args":
        if extract_numbers:
            # сбор только целых чисел
            for element in args:
                if isinstance(element, int):
                    collected_numbers.append(element)
            return collected_numbers
        else:
            for element in args:
                collected_string += str(element)  # преобразуем в строку и добавляем
            return collected_string

    elif mode == "kwargs":
        for key, value in kwargs.items():
            collected_string += f"Key: {key}, Value: {value}"
        return collected_string

    else:
        raise ValueError("Недопустимое значение mode. Разрешены только 'args' или 'kwargs'.")


print(process_arguments("args", True, 1, 2, 3, "hello", 4))
print(process_arguments("args", False, 1, 2, 3, "hello"))
print(process_arguments("kwargs", False, a=1, b=2, c=3))