import pytest
from twttr import shorten

def main():
    test_twttr_lower()
    test_twttr_upper()
    test_twttr_num()
    test_twttr_punct()
    test_twttr_other_upper()

def test_twttr_lower():
    assert "a" not in shorten("abcdefghijklmnopqrstuvwxyz")
    assert "e" not in shorten("abcdefghijklmnopqrstuvwxyz")
    assert "i" not in shorten("abcdefghijklmnopqrstuvwxyz")
    assert "o" not in shorten("abcdefghijklmnopqrstuvwxyz")
    assert "u" not in shorten("abcdefghijklmnopqrstuvwxyz")

def test_twttr_upper():
    assert "A" not in shorten("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    assert "E" not in shorten("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    assert "I" not in shorten("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    assert "O" not in shorten("ABCDEFGHIJKLMNOPQRSTUVWXYZ")
    assert "U" not in shorten("ABCDEFGHIJKLMNOPQRSTUVWXYZ")

def test_twttr_num():
    assert "2" in shorten("laskj fl2k3j l3 ")

def test_twttr_punct():
    assert "." in shorten("adg asga. sdg a")

def test_twttr_other_upper():
    assert "B" not in shorten("AbCDEFGHIJKLMNOPQRSTUVWXYZ")


if __name__ == "__main__":
    main()
