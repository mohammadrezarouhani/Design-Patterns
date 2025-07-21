# ✅ Key Point: Adapter Design Pattern

# When to use:
# When two components have incompatible interfaces, but you need them to work together without changing their source code.

# Core idea:

#     "Don’t change the plug or the socket – use an adapter in between."

# 🧠 Example Scenario

#     You have a drawing interface that can only draw points (e.g., draw_point(x, y)).

#     But your shapes are defined as lines (start and end points).

#     You adapt lines to a list of points, and then pass them to the drawing interface.


from collections.abc import Iterable

class Point:
    def __init__(self, x, y): self.x, self.y = x, y
    def __repr__(self): return f"({self.x},{self.y})"

def draw_point(p: Point):
    print(f". Drawing point at {p}")

class Line:
    def __init__(self, start: Point, end: Point):
        self.start, self.end = start, end

class LineToPointAdapter(Iterable):
    def __init__(self, line: Line):
        self.points = []
        if line.start.x == line.end.x:
            for y in range(line.start.y, line.end.y + 1):
                self.points.append(Point(line.start.x, y))
        elif line.start.y == line.end.y:
            for x in range(line.start.x, line.end.x + 1):
                self.points.append(Point(x, line.start.y))

    def __iter__(self):
        return iter(self.points)

def draw_shape(shape):
    for line in shape:
        adapter = LineToPointAdapter(line)
        for point in adapter:
            draw_point(point)

# --- Example use ---
line1 = Line(Point(1, 1), Point(1, 5))
line2 = Line(Point(1, 5), Point(5, 5))

draw_shape([line1, line2])
