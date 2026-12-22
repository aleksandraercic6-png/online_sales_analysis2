import random
from product import Product
from product_manager import ProductManager
from cart import Cart

def main():
    manager = ProductManager()

    p1 = Product("Laptop", 85000, 5)
    p2 = Product("Miš", 2500, 20)
    p3 = Product("Tastatura", 6000, 12)
    p4 = Product("Monitor", 24000, 8)
    p5 = Product("Slušalice", 4500, 15)

    manager.add_product(p1)
    manager.add_product(p2)
    manager.add_product(p3)
    manager.add_product(p4)
    manager.add_product(p5)

    print("--- Dostupni proizvodi ---")
    manager.display_all_products()
    manager.get_total_inventory_value()

    cart = Cart()
    for prod in random.sample(manager.products, 3):
        cart.add_to_cart(prod, 1)

    cart.display_cart()

if __name__ == "__main__":
    main()
