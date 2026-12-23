# ## A · Inherit a useful operation · 9 min
# 
# Goal: Reuse a parent method on a child instance.
# 
# Point already stores x and can move right. Implement NamedPoint(Point): initialize the inherited x and store name. Reuse move without redefining it. After p = NamedPoint("start", 2), p.move(3) returns 5 and p.name remains "start". A second point must stay unchanged.
# 
# Optional extra: Move by a negative distance and explain the new x.

class Point:
    def __init__(self, x):
        self.x = x
    def move(self, distance):
        self.x += distance
        return self.x

class NamedPoint(Point):
    def __init__(self, name, x):
        pass

# Add your instance checks here.
