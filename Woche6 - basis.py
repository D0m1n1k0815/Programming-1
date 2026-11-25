class Animal:
    def __init__(self, name):
        self.name = name


class Dog(Animal):
    def __init__(self, name, toy):
        super().__init__(name)

        self.toy = toy

    def make_sound(self):
        print("Woof!")


class Cat(Animal):
    def __init__(self, name, lives):
        super().__init__(name)

        self.lives = lives

    def make_sound(self):
        print("Meow!")


dog_1 = Dog("Bello", "Tennis Ball")
cat_1 = Cat("Mimi", 9)

animals = [dog_1, cat_1]

for animal in animals:
    animal.make_sound()