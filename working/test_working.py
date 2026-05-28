import pytest
from working import convert

def main ():
    test_1()
    test_2()
    test_3()

def test_1():
    #pass
    #assert convert("cat") is ValueError
    with pytest.raises(ValueError):
        convert("cat")

def test_2():
    assert convert("9 AM to 5 PM") == "09:00 to 17:00"
    assert convert("9:00 AM to 5:00 PM") == "09:00 to 17:00"


def test_3():
    #pass
    #assert convert("1:70 AM to 5 PM") is ValueError
    with pytest.raises(ValueError):
        convert("1:70 AM to 5 PM")

if __name__ == "__main__":
    main()

