from shop.cart import Cart


def test_new_cart_is_empty():
    assert Cart().total() == 0


def test_total_counts_quantity():
    cart = Cart()
    cart.add("mug", 8, quantity=3)
    assert cart.total() == 24


def test_adding_an_item_twice_adds_up():
    cart = Cart()
    cart.add("mug", 8)
    cart.add("mug", 8)
    assert cart.items["mug"] == (8, 2)


def test_remove_item():
    cart = Cart()
    cart.add("mug", 8)
    cart.remove("mug")
    assert cart.items == {}
