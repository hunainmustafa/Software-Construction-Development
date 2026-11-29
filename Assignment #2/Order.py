
class Order:
    def __init__(self, customer_name):
        self.customer_name = customer_name
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def calculate_total(self):
        return sum(product.get_price() for product in self.products)

    def display_order(self):
        print("\n========== ORDER DETAILS ==========")
        print(f"Customer: {self.customer_name}")
        print("-----------------------------------")

        for product in self.products:
            print(
                f"{product.name} ({product.get_type()}): "
                f"${product.get_price():.2f}"
            )

        print("-----------------------------------")
        print(f"Order Total: ${self.calculate_total():.2f}")

    def checkout(self, payment_method):
        if not self.products:
            print("Cannot checkout an empty order.")
            return False

        total = self.calculate_total()

        print("\n========== CHECKOUT ==========")
        print(f"Amount to pay: ${total:.2f}")

        success = payment_method.pay(total)

        if success:
            print("Order completed successfully!")

        return success
