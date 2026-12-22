import random
from product import Product
from product_manager import ProductManager
from cart import Cart

def main():
    manager = ProductManager()

    p1 = Product("Gaming Laptop", 120000, 3)
    p2 = Product("Bežični Miš", 3500, 15)
    p3 = Product("Mehanička Tastatura", 9000, 10)
    p4 = Product("4K Monitor", 38000, 6)

    manager.add_product(p1)
    manager.add_product(p2)
    manager.add_product(p3)
    manager.add_product(p4)

    cart = Cart()
    for prod in random.sample(manager.products, 3):
        cart.add_to_cart(prod, 1)

    cart.display_cart()

if __name__ == "__main__":
    main()
