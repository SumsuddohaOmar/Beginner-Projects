from db import get_conn
from utils import _key
class Item:
    def __init__(self, name, price, quantity):
        self.name = name
        self.quantity = quantity
        self.price = price

class Order:
    def __init__(self):
        self.items = {}

    def add_item_to_cart(self, item, quantity):
        item_name = _key(item.name)
        current = self.items.get(item_name, 0)
        if current:
            _item,item_quantity = self.items[item_name]
        else:
            item_quantity = 0
        if item_quantity + quantity <= item.quantity:
            if item_name in self.items:
                self.items[item_name] = (item,item_quantity + quantity)
                print(f"{quantity}pcs {item.name} added to cart.")
            else:
                self.items[item_name] = (item,quantity)
                print(f"{quantity}pcs {item.name} added to cart.")
        else:
            print(
                f"We have only {item.quantity - item_quantity}pcs stock for {item.name}. Sorry for the inconvience"
            )

    def remove_item_from_cart(self, item_name):
        item_name = _key(item_name)
        if item_name in self.items:
            del self.items[item_name]
            print(f"{item_name} removed from cart.")
        else:
            print(f"{item_name} not added in cart.")

    @property
    def total_price(self):
        return sum(item[0].price * item[1] for item in self.items.values())

    def updating_cart_quantity(self):
        conn = get_conn()
        cursor = conn.cursor()
        for item in self.items:
            cursor.execute("UPDATE menu SET quantity = quantity - %s WHERE name = %s",
                        (self.items[item][1],item)
            )
        conn.commit()
        cursor.close()

    def clear_cart(self):
        self.items = {}