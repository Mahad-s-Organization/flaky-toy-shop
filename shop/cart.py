"""The shopping cart."""


class Cart:
    def __init__(self):
        self.items = {}

    def add(self, name, price, quantity=1):
        _, existing = self.items.get(name, (price, 0))
        self.items[name] = (price, existing + quantity)

    def remove(self, name):
        del self.items[name]

    def total(self):
        return sum(price * quantity for price, quantity in self.items.values())
