class Shape:
    def area(self):
        return 0

class Rectangle(Shape):
    def __init__(self, length, width):
        self.length = length
        self.width = width

    def area(self):
        return self.length * self.width

if __name__ == "__main__":
    my_rect = Rectangle(5, 10)
    print(f"Площа прямокутника: {my_rect.area()}")
