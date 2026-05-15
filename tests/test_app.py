import pytest

from app import add


def test_add_positive_integers():
    assert add(2, 3) == 5


def test_add_with_zero():
    assert add(0, 7) == 7
