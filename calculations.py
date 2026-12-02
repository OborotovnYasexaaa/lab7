def calculate_average(numbers):
    if not numbers:
        raise ValueError("СПИСОК ПУСТ")
    suma = 0
    for number in numbers:
        suma = suma + number
    return suma / (len(numbers))


def find_max(numbers):
    if not numbers:
        raise ValueError("СПИСОК ПУСТ")
    max_n = numbers[0]
    for number in numbers:
        if number > max_n:  # noqa: PLR1730
            max_n = number
    return max_n


def count_positive(numbers):
    count = 0
    for number in numbers:
        if number > 0:
            count = count + 1
    return count


def analyze(numbers):
    if not numbers:
        raise ValueError("СПИСОК ПУСТ")
    suma = 0
    max_n = numbers[0]
    min_n = numbers[0]
    for number in numbers:
        suma += number
        if number > max_n:  # noqa: PLR1730
            max_n = number
        if number < min_n:  # noqa: PLR1730
            min_n = number
    return min_n, max_n, suma / len(numbers)
