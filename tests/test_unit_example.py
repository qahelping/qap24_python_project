import pytest


def sum_var(a, b):
    if isinstance(a, (int, float)) or isinstance(b, (int, float)):
        return a + b
    return "ERROR"


@pytest.mark.parametrize(
    ("a", "b", "expected"),
    [
        (2, 3, 5),
        (0.3, 0.0, 0.3),
        pytest.param(0, 0, 0, marks=pytest.mark.only),
    ],
    ids=["integers", "floats", "zeros"],
)
def test_positive_sum_var(a, b, expected):
    assert sum_var(a, b) == expected


@pytest.mark.parametrize(
    ("a", "b"),
    [
        ("1", "2"),
        ([2], [3]),
        ({"param": 2}, {"param": 3}),
        pytest.param("", "", marks=pytest.mark.only),
    ],
    ids=["strings", "lists", "dictionaries", "empty-strings"],
)
def test_negative_sum_var(a, b):
    assert sum_var(a, b) == "ERROR"


@pytest.mark.only
def test_sum_var_blank_only_one_negative():
    """Пример из практикума: смешанные типы выявляют ошибку в условии sum_var."""
    assert sum_var("", 5) == "ERROR"


class TestSumContract:
    def test_requires_two_arguments(self):
        with pytest.raises(TypeError):
            sum_var(0.3, 0.0, 0.0)

    def test_float_result(self):
        assert isinstance(sum_var(0.3, 0.0), float)
