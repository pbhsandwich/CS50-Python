import pytest
from um import count

def main():
    test_1()
    test_2()
    test_3()

def test_1(): # basic tests
    assert count("um") == 1
    assert count("um um") == 2

def test_2():
    # test no "um". The "fail" case
    assert count("yummy") == 0


def test_3():
    # test complicated instances of "um"
    assert count("Um, thanks, um...") == 2
    assert count("Tahnks, um, ") == 1
    assert count("um?") == 1



if __name__ == "__main__":
    main()
