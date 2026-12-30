from shop.pricing import format_price, shipping_fee
from shop.settings import SETTINGS


def test_price_format():
    assert format_price(5) == "5.00 USD"


def test_small_orders_pay_shipping():
    assert shipping_fee(20) == 5


def test_large_orders_ship_free():
    assert shipping_fee(80) == 0


def test_price_in_euros(monkeypatch):
    monkeypatch.setitem(SETTINGS, "currency", "EUR")
    assert format_price(5) == "5.00 EUR"
