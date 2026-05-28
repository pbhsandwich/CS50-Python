import pytest
from plates import is_valid

def main():
    test_correct()
    test_lagging_alpha()
    test_leading_zero()
    test_punct()
    test_length()
    test_beginning()


def test_correct():
    assert is_valid("CS50") == True
    assert is_valid("50CS") == False

def test_leading_zero():
    assert is_valid("CS05") == False

def test_lagging_alpha():
    assert is_valid("CS50P") == False

def test_punct():
    assert is_valid("PI3.14") == False

def test_length():
    assert is_valid("H") == False
    assert is_valid("OUTATIME") == False

def test_beginning():
    assert is_valid("45") == False

if __name__ == "__main__":
    main()
