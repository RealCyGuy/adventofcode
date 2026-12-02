from utils.api import get_input

inp = get_input(2)

waypoints = "roygbv"
rearrange = "rvbgyo"

distance = 0
prev = 0

for char in sorted(inp, key=lambda x: rearrange.index(x)):
    now = waypoints.index(char)

    diff = now - prev
    if diff <= 0:
        diff += 6
    distance += diff

    prev = now

print(distance)
