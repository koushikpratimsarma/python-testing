
from bank import deposit, withdraw


def test_deposit():
    result = deposit(1000, 500)

    assert result == 1500
def test_withdraw():
    result = withdraw(1000, 500)

    assert result == 500