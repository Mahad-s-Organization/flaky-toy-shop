import pytest

from shop.discounts import DISCOUNTS, apply_discount, load_default_discounts, register_discount


def test_unknown_code_is_rejected():
    with pytest.raises(ValueError):
        apply_discount(100, "NOPE")


def test_default_discounts_are_loaded():
    load_default_discounts()
    assert "WELCOME10" in DISCOUNTS


def test_welcome_discount():
    assert apply_discount(100, "WELCOME10") == 90


def test_custom_discount():
    register_discount("HALF", 50)
    assert apply_discount(80, "HALF") == 40
