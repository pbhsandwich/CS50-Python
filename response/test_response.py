import pytest
from response import validate

def main():
    test_1()
    test_2()
    test_3()


def test_1(): # vanilla correct
    assert validate("jacobvwinters@gmail.com") == "Valid"

def test_2(): # vanilla incorrect
    assert validate("malan at harvard dot edu") == "Invalid"


def test_3(): # corner cases
    assert validate("com@gmail.com") == "Valid"
    assert validate("malan@@@harvard.edu")

if __name__ == "__main__":
    main()
