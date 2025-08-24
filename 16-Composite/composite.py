from abc import ABC, abstractmethod
from collections.abc import Iterable


# when we have hierarchical structures
# and we want to treat individual objects and compositions uniformly
# we can use the Composite pattern


class Component(Iterable, ABC):
    @abstractmethod
    def render(self):
        pass


class Group(Component):
    def __init__(self):
        self.children = []

    def add(self, component: Component):
        self.children.append(component)

    def remove(self, component: Component):
        self.children.remove(component)

    def render(self):
        for child in self.children:
            child.render()

    def __iter__(self):
        return iter(self.children)


class Shape:
    def __init__(self, name):
        self.name = name

    def render(self):
        print(f"Rendering {self.name}")


if __name__ == "__main__":
    circle = Shape("Circle")
    square = Shape("Square")
    triangle = Shape("Triangle")

    group1 = Group()
    group1.add(circle)
    group1.add(square)

    group2 = Group()
    group2.add(triangle)
    group2.add(group1)
    group2.render()

    