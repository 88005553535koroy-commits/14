class Restaurant:
    def __init__(self, restaurant_name, cuisine_type, rating=0):
        self.restaurant_name = restaurant_name
        self.cuisine_type = cuisine_type
        self.rating = rating  # начальный рейтинг

    def describe_restaurant(self):
        print(f"{self.restaurant_name} - {self.cuisine_type} кухня")

    def open_restaurant(self):
        print(f"{self.restaurant_name} открыт!")

class IceCreamStand(Restaurant):
    def __init__(self, restaurant_name, cuisine_type, flavors):
        super().__init__(restaurant_name, cuisine_type)
        self.flavors = flavors

    def show_flavors(self):
        print("Сорта мороженого:")
        for f in self.flavors:
            print(f"- {f}")

stand = IceCreamStand("Сладкий рожок", "Десертная", ["Ванильное", "Шоколадное", "Клубничное"])
stand.show_flavors()