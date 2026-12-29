"""Discount codes."""

DISCOUNTS = {}


def register_discount(code, percent):
    DISCOUNTS[code] = percent


def load_default_discounts():
    register_discount("WELCOME10", 10)
    register_discount("SUMMER25", 25)


def apply_discount(price, code):
    if code not in DISCOUNTS:
        raise ValueError(f"unknown discount code: {code}")
    return price * (100 - DISCOUNTS[code]) / 100
