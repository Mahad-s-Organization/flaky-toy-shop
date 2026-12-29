"""Orders."""

ORDER_HISTORY = []


class Order:
    def __init__(self, cart):
        self.total = cart.total()
        self.paid = False

    def pay(self):
        self.paid = True


def place_order(cart):
    order = Order(cart)
    ORDER_HISTORY.append(order)
    return order
