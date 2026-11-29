
from abc import ABC, abstractmethod


class PaymentMethod(ABC):
    @abstractmethod
    def pay(self, amount):
        pass


class CardPayment(PaymentMethod):
    def __init__(self, card_holder):
        self.card_holder = card_holder

    def pay(self, amount):
        print(f"Processing card payment for {self.card_holder}...")
        print(f"Card payment successful: ${amount:.2f}")
        return True


class CashPayment(PaymentMethod):
    def pay(self, amount):
        print("Processing cash payment...")
        print(f"Cash payment successful: ${amount:.2f}")
        return True
