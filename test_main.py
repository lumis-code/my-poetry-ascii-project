import pytest
from main import load_font

def test_load_font_length():
    letters = load_font("standard.txt")
    assert len(letters) >= 95
    assert len(letters[0]) == 8

def test_char_index():
    char = " " # Пробел
    index = ord(char) - 32
    assert index == 0
