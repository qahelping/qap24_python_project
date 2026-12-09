import pytest
from faker import Faker


@pytest.fixture
def random_address():
    print("Подготовка адреса")
    yield Faker().address()
    print("Проверка адреса завершена")


def create_user(name, email, password, age):
    pass


@pytest.fixture
def sample_user():
    fake = Faker()
    print("Подготовка пользователя")
    yield create_user(
        name=fake.name(),
        email=fake.email(),
        password=fake.password(),
        age=fake.random_digit(),
    )
    print("Проверка пользователя завершена")
