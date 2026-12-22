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

    def remove_product_by_name(self, name):
        for product in self.products:
            if product.name.lower() == name.lower():
                self.products.remove(product)
                print(f"Proizvod '{name}' je uklonjen.")
                return
        print(f"Proizvod '{name}' nije pronađen.")
