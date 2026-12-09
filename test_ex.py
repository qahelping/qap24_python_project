def calculate_delivery(order_amount: float) -> int:

    if not isinstance(order_amount, int | float):
        return 1

    if order_amount < 0:
        return "Сумма заказа не может быть отрицательной"

    if order_amount >= 100:
        return 0

    if order_amount >= 50:
        return 5

    return 10


# Вводимое значение не является числом
def test_not_number():
    lst = ["st1r", {"e": 2}, {2, "abr"}, (1,), []]
    for i in lst:
        assert calculate_delivery(i) == "ERROR", f"STR: {i}"
