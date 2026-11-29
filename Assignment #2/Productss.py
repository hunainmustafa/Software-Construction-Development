
from abc import ABC, abstractmethod


class Product(ABC):
    def __init__(self, name, price):
        self.name = name
        self.price = price

    @abstractmethod
    def get_price(self):
        pass

    @abstractmethod
    def get_type(self):
        pass


class PhysicalProduct(Product):
    def __init__(self, name, price, shipping_cost):
        super().__init__(name, price)
        self.shipping_cost = shipping_cost

    def get_price(self):
        return self.price + self.shipping_cost

    def get_type(self):
        return "Physical"


class DigitalProduct(Product):
    def __init__(self, name, price):
        super().__init__(name, price)

    def get_price(self):
        return self.price

    def get_type(self):
        return "Digital"
