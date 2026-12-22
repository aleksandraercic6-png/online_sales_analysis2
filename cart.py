class Cart:
    def __init__(self):
        self.cart_items = []

    def add_to_cart(self, product, quantity=1):
        if product.quantity >= quantity:
            self.cart_items.append((product, quantity))
            print(f"Dodato u korpu: {product.name} (x{quantity})")
        else:
            print(f"Nema dovoljno zaliha za: {product.name}")

    def calculate_total(self):
        return sum(item.price * qty for item, qty in self.cart_items)

    def display_cart(self):
        print("\n--- Sadržaj korpe ---")
        if not self.cart_items:
            print("Korpa je prazna.")
            return
        for item, qty in self.cart_items:
            print(f"{item.name} - {qty} kom. x {item.price} RSD = {item.price * qty} RSD")
        print(f"Ukupan iznos za naplatu: {self.calculate_total()} RSD")
