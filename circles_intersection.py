from circles_stats import has_intersection
from circles_intersection_draw import draw_data

circle_1 = {"x": 0, "y": 0, "r": 3}
circle_2 = {"x": 4, "y": 0, "r": 3}

result = has_intersection(circle_1, circle_2)

if result ["intersects"]:
    print ("Kružnice se protínají")
else:
    print ("kružnice se neprotínají")

draw_data(circle_1, circle_2)