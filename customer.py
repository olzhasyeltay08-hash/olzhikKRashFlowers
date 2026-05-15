import random


class Customer:

    def __init__(self):

        self.orders = [

            "Rose",
            "Tulip",
            "Lily"

        ]

        self.current_order = random.choice(
            self.orders
        )

    def new_order(self):

        self.current_order = random.choice(
            self.orders
        )