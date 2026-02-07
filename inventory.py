class Inventory:
    def __init__(self):
        self.products = {}

    def add_product(self, name, price, quantity):
        self.products[name] = {
            "price": price,
            "quantity": quantity
        }

    def check_stock(self, name, qty):
        if name not in self.products:
            raise Exception("Product not found")

        if self.products[name]["quantity"] < qty:
            raise Exception("Insufficient stock")

    def reduce_stock(self, name, qty):
        self.products[name]["quantity"] -= qty
