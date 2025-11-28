def tri_area(base, height):
    return (base * height) / 2


assert tri_area(3, 2) == 3.0
assert tri_area(7, 4) == 14.0
assert tri_area(10, 10) == 50.0
assert tri_area(5, 5) == 12.5
assert tri_area(0, 5) == 0.0

