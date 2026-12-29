"""Prices and shipping."""

from shop.settings import SETTINGS

SHIPPING_FEE = 5


def format_price(amount):
    return f"{amount:.2f} {SETTINGS['currency']}"


def shipping_fee(total):
    return 0 if total > SETTINGS["free_shipping_over"] else SHIPPING_FEE
