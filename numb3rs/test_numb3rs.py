import pytest
from numb3rs import validate

def main():
    pass
    # call all test functions here
    test_alpha()
    test_range()

def test_alpha():
    assert validate("cat") == False
    assert validate(".@(*#&$)") == False


def test_range():
    #matches := re.search(r"^([0-9]|[1-9][0-9]|[1-9][0-9][0-9])\.([0-9]|[1-9][0-9]|[1-9][0-9][0-9])\.([0-9]|[1-9][0-9]|[1-9][0-9][0-9])\.([0-9]|[1-9][0-9]|[1-9][0-9][0-9])$", ip)
    assert validate("256.255.255.255") == False
    assert validate("255.256.255.255") == False
    assert validate("255.255.256.255") == False
    assert validate("255.255.255.256") == False
    assert validate("000.000.000.000") == False
    assert validate("1.12.123.123") == True
    assert validate("1.1.1.1.1") == False

if __name__ == "__main__":
    main()

