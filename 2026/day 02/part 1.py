from utils.api import get_input

inp = get_input(2)

waypoints = "roygbv"

distance = 0
prev = 0

for char in inp:
    now = waypoints.index(char)

    diff = now - prev
    if diff <= 0:
        diff += 6
    distance += diff

    prev = now

print(distance)
