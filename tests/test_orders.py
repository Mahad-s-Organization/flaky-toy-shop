from shop.cart import Cart
from shop.orders import ORDER_HISTORY, Order, place_order


def test_new_order_is_unpaid():
    assert not Order(Cart()).paid


def test_paying_an_order():
    order = Order(Cart())
    order.pay()
    assert order.paid


def test_placed_order_is_in_the_history():
    cart = Cart()
    cart.add("mug", 8)
    place_order(cart)
    assert len(ORDER_HISTORY) == 1
