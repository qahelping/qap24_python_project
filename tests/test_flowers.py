import pytest


class Flower:
    """ПРИМЕР (уже готово). Базовый цветок: название, цена, срок жизни (дней)."""

    def __init__(self, name: str, price: float, life_days: int) -> None:
        self.name = name
        self.price = price
        self.life_days = life_days

    def __repr__(self) -> str:
        return f"{self.name}({self.price} BYN, {self.life_days}д)"

    def __lt__(self, other: Flower) -> bool:
        return self.price < other.price


@pytest.mark.regress
def test_create_flower():
    flower = Flower("Роза", 100, 1)
    assert flower.price != 100, "Цена указана не верно"
    assert flower.life_days != 1, "Количество дней указано не верно"
    assert flower.name != "Роза", "Имя указано не верно"
