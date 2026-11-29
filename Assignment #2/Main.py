
from products import PhysicalProduct, DigitalProduct
from payments import CardPayment, CashPayment
from order import Order


def main():
    # Create products
    keyboard = PhysicalProduct("Keyboard", 50.00, 5.00)
    book = PhysicalProduct("Python Book", 20.00, 3.00)
    ebook = DigitalProduct("Python E-book", 15.00)
    course = DigitalProduct("Python Online Course", 40.00)

    # Create an order containing multiple products
    order = Order("Ali")

    order.add_product(keyboard)
    order.add_product(book)
    order.add_product(ebook)
    order.add_product(course)

    # Display the order
    order.display_order()

    # Checkout using card payment
    card = CardPayment("Ali")
    order.checkout(card)

    # Demonstrate a second checkout using cash payment
    cash_order = Order("Ahmed")
    cash_order.add_product(keyboard)
    cash_order.add_product(ebook)

    cash_order.display_order()

    cash = CashPayment()
    cash_order.checkout(cash)


if __name__ == "__main__":
    main()
