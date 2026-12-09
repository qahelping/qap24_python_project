"""Примеры assert и фикстур. Три проверки намеренно показывают отчёт о падении."""

import math

import pytest


@pytest.mark.asert
def test_title_matches_expected():
    actual_title = "Example1"
    expected_title = "Example"
    assert actual_title == expected_title, "Заголовок отличается от ожидаемого"


@pytest.mark.asert
@pytest.mark.parametrize("value", [True, 1, 0], ids=["true", "one", "zero"])
def test_value_equals_true(value):
    expected = True
    assert value == expected


@pytest.mark.asert
def test_pi_matches_expected():
    assert math.pi == 3.15


@pytest.mark.asert
def test_list_contains_one():
    assert 1 in [1, 2, 3, 4]


@pytest.mark.asert
def test_dictionary_value():
    values = {"a": "1", "b": 2}
    assert values["a"] == "1"


@pytest.mark.asert
def test_missing_dictionary_key():
    values = {"a": "1", "b": 2}
    with pytest.raises(KeyError):
        values["1"]


@pytest.mark.fixture
def test_user_has_contact_details(sample_user):
    assert sample_user["name"]
    assert "@" in sample_user["email"]


def test_address_is_populated(random_address):
    assert random_address.strip()


@pytest.fixture
def cart() -> list[str]:
    return ["яблоко"]


@pytest.mark.fixture_only
def test_add_to_cart(cart):
    cart.append("хлеб")
    assert cart == ["яблоко", "хлеб"]
