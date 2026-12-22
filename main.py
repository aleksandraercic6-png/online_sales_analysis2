from product import Product
from product_manager import ProductManager

def main():
    manager = ProductManager()

    p1 = Product("Laptop", 85000, 5)
    p2 = Product("Miš", 2500, 20)
    p3 = Product("Tastatura", 6000, 12)
    p4 = Product("Monitor", 24000, 8)

    manager.add_product(p1)
    manager.add_product(p2)
    manager.add_product(p3)
    manager.add_product(p4)

    print("--- Dostupni proizvodi ---")
    manager.display_all_products()
    manager.get_total_inventory_value()

if __name__ == "__main__":
    main()
