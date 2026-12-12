from abc import ABC, abstractmethod


class DrawingAPI(ABC):
    @abstractmethod
    def draw(self, *kwargs):
        raise NotImplementedError


class CircleApi(DrawingAPI):
    def draw(self, x, y, radius):
        print(f"drawing circle with {x}-{y}-{radius}")


class RectangleAPi(DrawingAPI):
    def draw(self, x, y):
        print(f"drawing rectangle with {x}-{y}")


class TriangleApi(DrawingAPI):
    def draw(self, x, y, h):
        print(f"drawing Triangle with {x}-{y}-{h}")


class Shape:
    def draw(self):
        raise NotImplementedError

    def resize(self, factor):
        raise NotImplementedError


class CircleShape(Shape):
    def __init__(self, x, y, radius, drawing_api: DrawingAPI):
        self.x = x
        self.y = y
        self.radius = radius
        self.drawing_api = drawing_api

    def draw(self):
        self.drawing_api.draw(self.x, self.y, self.radius)

    def resize(self, factor):
        self.radius *= factor


class TriangleShape(Shape):
    def __init__(self, x, y,h, drawing_api: DrawingAPI):
        self.x = x
        self.y = y
        self.h = h
        self.drawing_api = drawing_api

    def draw(self):
        self.drawing_api.draw(self.x, self.y, self.h)

    def resize(self, factor):
        self.radius *= factor


circle = CircleShape(1, 2, 3, CircleApi())
triangle = TriangleShape(5, 7, 11, TriangleApi())

circle.draw()
triangle.draw()

circle.resize(2)
triangle.draw()
