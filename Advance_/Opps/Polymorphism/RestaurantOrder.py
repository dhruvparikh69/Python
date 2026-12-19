class RestaurantOrder:

    def __init__(self, food_amount):
        self.food_amount = food_amount

    def delivery_charge(self):
        return 20

    def final_bill(self):
        delivery = self.delivery_charge()
        total = self.food_amount + delivery

        print("Food Amount:", self.food_amount)
        print("Delivery:", delivery)
        print("Total:", total)


class SwiggyOrder:

    def __init__(self, food_amount):
        self.food_amount = food_amount

    def delivery_charge(self):
        return 50

    def final_bill(self):
        delivery = self.delivery_charge()
        total = self.food_amount + delivery

        print("Food Amount:", self.food_amount)
        print("Delivery:", delivery)
        print("Total:", total)

class ZomatoOrder:

    def __init__(self, food_amount):
        self.food_amount = food_amount

    def delivery_charge(self):
        return 40

    def final_bill(self):
        delivery = self.delivery_charge()
        total = self.food_amount + delivery

        print("Food Amount:", self.food_amount)
        print("Delivery:", delivery)
        print("Total", total)

orders = [
    ZomatoOrder(500),
    SwiggyOrder(500),
    RestaurantOrder(500)
]

for order in orders:
    order.final_bill()
    print()