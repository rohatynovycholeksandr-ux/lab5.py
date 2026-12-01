class Rectangle:
    def __init__(self, width, height):
        object.__setattr__(self, "_initialized", False)
        self.width = width
        self.height = height
        object.__setattr__(self, "_initialized", True)

    def __setattr__(self, name, value):
        if getattr(self, "_initialized", False):
            raise AttributeError("Об'єкт не можна змінювати!")
        object.__setattr__(self, name, value)

    @property
    def width(self):
        return self._width

    @width.setter
    def width(self, value):
        self._width = value

    @property
    def height(self):
        return self._height

    @height.setter
    def height(self, value):
        self._height = value

    def area(self):
        return self.width * self.height


class Square(Rectangle):
    def __init__(self, side):
        object.__setattr__(self, "_initialized", False)
        self.width = side
        object.__setattr__(self, "_initialized", True)

    @Rectangle.width.setter
    def width(self, value):
        self._width = value
        self._height = value

    @Rectangle.height.setter
    def height(self, value):
        self._width = value
        self._height = value


rect = Rectangle(5, 10)
square = Square(6)

print("Прямокутник:")
print("Ширина:", rect.width)
print("Висота:", rect.height)
print("Площа:", rect.area())

print("\nКвадрат:")
print("Ширина:", square.width)
print("Висота:", square.height)
print("Площа:", square.area())

try:
    square.width = 10
except AttributeError as error:
    print("\nПомилка:", error)
