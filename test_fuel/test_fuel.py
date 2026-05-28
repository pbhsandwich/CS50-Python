import pytest
from fuel import convert
from fuel import gauge

def main():
    test_convert()
    test_gauge()

def test_convert():
    assert convert("4/5") == 80
    with pytest.raises(ValueError):
        convert("a/4")
    with pytest.raises(ValueError):
        convert("5/4")
    with pytest.raises(ZeroDivisionError):
        convert("5/0")

def test_gauge():
    assert gauge(30) == "30%"
    assert gauge(0) == "E"
    assert gauge(1) == "E"
    assert gauge(99) == "F"

if __name__ == "__main__":
    main()
