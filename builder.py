class PizzaBuilder:
    def __init__(self):
        self.toppings = []
    def add(self, t):
        self.toppings.append(t)
        return self
    def build(self):
        return {"toppings": self.toppings}

pizza = PizzaBuilder().add("cheese").add("olives").build()
