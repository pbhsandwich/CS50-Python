import pytest
# from seasons import each function to test
from seasons import get_bday

def main():
    test_one()
    test_two()


def test_one(): # Tests that program exits under incorrectly formatted inputs
    with pytest.raises(SystemExit):
        get_bday("09 September 2024")
        get_bday("alskdjf")

def test_two():
    ...




if __name__ == "__main__":
    main()
