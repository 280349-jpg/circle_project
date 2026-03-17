import math

def distance (x1, y1, x2, y2):
    return math.sqrt((x2 - x1)**2 + (y2 - y1)**2)

def has_intersection(circle_1, circle_2):
    x1, y1, r1 = circle_1["x"], circle_1["y"], circle_1["r"]
    x1, y1, r1 = circle_2["x"], circle_2["y"], circle_2["r"]

    d = distance(x1, y1, x2, y2)
    if d > r1 + r2:
        return {"intersects": False, "intersection_count": 0}
    elif d == r1 + r2:
        return {"intersects": True, "intersection_count": 1}
    elif d < abs(r1 - r2):
        return {"intersects": False, "intersection_count": 0}
    else:
        return {"intersects": True, "intersection_count": 2}