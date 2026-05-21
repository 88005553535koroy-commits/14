class IceCreamStand:
    def __init__(self, name, location, work_time):
        self.name = name
        self.location = location
        self.work_time = work_time
        self.flavors = []  # список сортов
        self.stick_icecream = []  # на палочке
        self.soft_icecream = []  # мягкое

    # Добавить
    def add_flavor(self, flavor):
        self.flavors.append(flavor)
        print(f"Добавлен сорт: {flavor}")

    # Удалить
    def remove_flavor(self, flavor):
        if flavor in self.flavors:
            self.flavors.remove(flavor)
            print(f"Удалён сорт: {flavor}")
        else:
            print(f"Сорт {flavor} не найден")

    def has_flavor(self, flavor):
        if flavor in self.flavors:
            print(f"{flavor} есть в наличии")
            return True
        else:
            print(f"{flavor} нет в наличии")
            return False

    def add_stick(self, flavor):
        self.stick_icecream.append(flavor)

    def add_soft(self, flavor):
        self.soft_icecream.append(flavor)

    # Показать всё
    def show_all(self):
        print(f"\n--- {self.name} ({self.location}) ---")
        print(f"Время работы: {self.work_time}")
        print(f"Сорта в стаканчике: {self.flavors}")
        print(f"На палочке: {self.stick_icecream}")
        print(f"Мягкое: {self.soft_icecream}")

cafe = IceCreamStand("Сладкий рожок", "ул. Центральная, 5", "10:00-22:00")

cafe.add_flavor("Ванильное")
cafe.add_flavor("Шоколадное")
cafe.has_flavor("Ванильное")
cafe.remove_flavor("Клубничное")

cafe.add_stick("Эскимо")
cafe.add_soft("Пломбир")

cafe.show_all()