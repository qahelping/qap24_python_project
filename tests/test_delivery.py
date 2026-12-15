def calculate_delivery(order_amount: float) -> int:
    if order_amount < 0:
        return "Сумма заказа не может быть отрицательной"

    if order_amount >= 100:
        return 0

    if order_amount >= 50:
        return 5

    return 10


def test_delivery_boundary_0():
    result = calculate_delivery(0)
    assert result == 10


def test_delivery_small_sum():
    result = calculate_delivery(30)
    assert result == 10


def test_delivery_boundary_49():
    result = calculate_delivery(49)
    assert result == 10


def test_delivery_boundary_50():
    result = calculate_delivery(50)
    assert result == 5


def test_delivery_medium_sum():
    result = calculate_delivery(70)
    assert result == 5


def test_delivery_boundary_99():
    result = calculate_delivery(99)
    assert result == 5


def test_delivery_boundary_100():
    result = calculate_delivery(100)
    assert result == 0


def test_delivery_large_sum():
    result = calculate_delivery(103)
    assert result == 0


def test_delivery_negative_value():
    result = calculate_delivery(-1)
    assert result == "Сумма заказа не может быть отрицательной"
