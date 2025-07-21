# 🧠 What is the Bridge Pattern?

# Definition:

#     The Bridge pattern is a structural design pattern that decouples abstraction from its implementation, so that they can evolve independently.

# ✅ When to Use

# Use the Bridge pattern when:

#     You want to separate what you do (abstraction) from how you do it (implementation).

#     You expect multiple variations in both the abstraction and implementation.

#     You want to avoid a combinatorial explosion of subclasses (e.g., RedCircle, GreenSquare, etc.).

# 💡 Analogy

# Think of a remote control (abstraction) and a TV brand (implementation).
# You can have multiple types of remotes and multiple types of TVs — the bridge lets you mix and match freely.
# 🔁 Adapter vs Bridge
# Pattern	Purpose	Use when…
# Adapter	Make two incompatible interfaces work	You can't change the classes
# Bridge	Separate abstraction from implementation	You want both sides to be extensible
# ✅ UML Structure

#                                            Abstraction
#                                            |
#                                            v
#                                            [RefinedAbstraction] ---> [Implementor Interface]
#                                                                            |
#                                                                            v
#                                                                    [ConcreteImplementor]

# ✅ Python Example

# Let’s say we have:

#     Abstraction = Shape

#     Implementation = DrawingAPI (could be SVG, raster, etc.)

class DrawingAPI:
    def draw_circle(self, x, y, radius):
        raise NotImplementedError

class DrawingAPI1(DrawingAPI):
    def draw_circle(self, x, y, radius):
        print(f"API1: Drawing circle at ({x}, {y}) with radius {radius}")

class DrawingAPI2(DrawingAPI):
    def draw_circle(self, x, y, radius):
        print(f"API2: Drawing circle at ({x}, {y}) with radius {radius}")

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
        self.drawing_api.draw_circle(self.x, self.y, self.radius)

    def resize(self, factor):
        self.radius *= factor


circle1 = CircleShape(1, 2, 3, DrawingAPI1())
circle2 = CircleShape(5, 7, 11, DrawingAPI2())

circle1.draw()
circle2.draw()

circle1.resize(2)
circle1.draw()
