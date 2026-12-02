import pytest

from calculations import analyze, calculate_average, count_positive, find_max

"""поиск среднего и ошибки если список пуст"""


def test_average_empty_list():
    with pytest.raises(ValueError):
        calculate_average([])


def test_calculate_average1():
    numbers = [10, 20, 30]
    assert calculate_average(numbers) == 20


def test_calculate_average2():
    numbers = [-10, 0, 10]
    assert calculate_average(numbers) == 0


"""нахождения максимума и ошибки если список пуст"""


def test_find_max1():
    numbers = [3, 15, 7]
    assert find_max(numbers) == 15


def test_find_max2():
    numbers = [-10, -5, -20]
    assert find_max(numbers) == -5


def test_find_max_empty_list():
    with pytest.raises(ValueError):
        find_max([])


"""подсчёт положительных чисел"""


def test_count_positive1():
    numbers = [0, 1, 5]
    assert count_positive(numbers) == 2


def test_count_positive2():
    numbers = [-5, -2, 0]
    assert count_positive(numbers) == 0


"""проверка функции 14 задания и ошибки при пустом списке
                                мин макс среднее значение"""


def test_analyze1():
    assert analyze([1, 2, 3]) == (1, 3, 2.0)


def test_analyze2():
    assert analyze([-10, -6, -20]) == (-20, -6, -12)


def test_analyze3():
    assert analyze([-1, 0, 1]) == (-1, 1, 0)


def test_analyze4():
    assert analyze([5]) == (5, 5, 5)


def test_analyze5():
    assert analyze([1.5, 2.5]) == (1.5, 2.5, 2.0)


def test_analyze_empty_list():
    with pytest.raises(ValueError):
        analyze([])
