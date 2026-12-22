class ProductManager:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def display_all_products(self):
        if not self.products:
            print("Nema dostupnih proizvoda.")
        for product in self.products:
            print(product.display_info())

    def get_total_inventory_value(self):
        total = sum(p.price * p.quantity for p in self.products)
        print(f"Ukupna vrednost inventara: {total} RSD")
        return total
