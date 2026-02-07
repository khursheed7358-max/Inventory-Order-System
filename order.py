class Order:
    def __init__(self, customer):
        self.customer = customer
        self.items = []

    def add_item(self, product, price, qty):
        self.items.append({
            "product": product,
            "price": price,
            "qty": qty
        })

    def calculate_total(self):
        total = 0
        for item in self.items:
            total += item["price"] * item["qty"]
        return total

    def generate_invoice(self):
        print("\n----- INVOICE -----")
        print(f"Customer: {self.customer.name}")
        for item in self.items:
            print(f"{item['product']} x {item['qty']} = {item['price'] * item['qty']}")
        print("-------------------")
        print(f"Total Amount: {self.calculate_total()}")
