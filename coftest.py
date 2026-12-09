import pytest


@pytest.fixture(autouse=True)
def start_test():
    print("\n+++START CONFTEST+++\n")
