class Bird:
    def lay_eggs(self):
        print("Bird lays eggs")

class Flyable:
    def fly(self):
        print("Flyable flies")

class Eagle(Bird, Flyable):
    def hunt(self):
        print("Eagle hunts")

if __name__ == "__main__":
    my_eagle = Eagle()
    my_eagle.lay_eggs()
    my_eagle.fly()
    my_eagle.hunt()
