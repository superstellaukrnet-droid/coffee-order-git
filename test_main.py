import pytest
from main import is_even


def test_even_positive_number():
    assert is_even(4) is True


def test_odd_positive_number():
    assert is_even(5) is False


def test_zero():
    assert is_even(0) is True


def test_negative_even_number():
    assert is_even(-2) is True


def test_invalid_input_string():
    with pytest.raises(TypeError):
        is_even("10")