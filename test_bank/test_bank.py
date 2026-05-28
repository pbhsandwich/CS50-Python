import pytest
from bank import value

def main():
    test_hello()
    test_h()
    test_other()
    test_alpha()

def test_hello():
    assert value("hello") == 0
    assert value("Hello") == 0

def test_h():
    assert value("hey there my dude") == 20

def test_other():
    assert value("yo my guy") == 100

def test_alpha():
    test_num = str(value("hello"))
    assert test_num.isnumeric() == True


if __name__ == "__main__":
    main()
