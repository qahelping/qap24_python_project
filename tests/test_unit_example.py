def sum_var(a, b):
    if isinstance(a, int) or isinstance(b, int) or isinstance(a, float) or isinstance(b, float):
        return a + b
    return "ERROR"


# сумма правильная - регрессионна/смоук
# тип данных которые передаются
# пустые значение в переменных
# целые числа, дробные, смешаннный
# не больше 2х чисел
# на выходе должно быть число


def test_sum_var():
    assert sum_var(2, 3) == 5


def test_sum_var_str_negative():
    assert sum_var(str(2), str(3)) == "ERROR"


def test_sum_var_lst_negative():
    assert sum_var([2], [3]) == "ERROR"


def test_sum_var_dict_negative():
    assert sum_var({"param": 2}, {"param": 3}) == "ERROR"


def test_sum_var_blank_all_negative():
    assert sum_var("", "") == "ERROR"


def test_sum_var_blank_only_one_negative():
    assert sum_var("", 5) == "ERROR"


def test_sum_var_0_negative():
    assert sum_var(0, 0) == 0


def test_sum_float_negative():
    assert sum_var(0.3, 0.0) == 0.3


def test_sum_more_than_2_negative():
    assert sum_var(0.3, 0.0, 0.0) == 0.3


def test_sum_should_be_int_negative():
    result = sum_var(0.3, 0.0)
    assert isinstance(result, float)
