from inventory import Inventory
from customer import Customer
from order import Order

def main():
    print("Application Started")

    inventory = Inventory()

    # Default products
    inventory.add_product("Laptop", 50000, 5)
    inventory.add_product("Mouse", 500, 20)

    customer = Customer("Khursheed", "khursheed@email.com")
    order = Order(customer)

    try:
        inventory.check_stock("Laptop", 1)
        order.add_item("Laptop", 50000, 1)
        inventory.reduce_stock("Laptop", 1)

        inventory.check_stock("Mouse", 2)
        order.add_item("Mouse", 500, 2)
        inventory.reduce_stock("Mouse", 2)

        customer.add_order(order)
        order.generate_invoice()

    except Exception as e:
        print("Error:", e)

    print("\nApplication Ended")

if __name__ == "__main__":
    main()    
