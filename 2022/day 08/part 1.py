from utils.api import get_input

inp = get_input(8)

visible = set()
grid = {}

for i, line in enumerate(inp.splitlines()):
    for j, height in enumerate(line):
        grid[(i, j)] = int(height)

for x in range(i + 1):
    for flipy in (True, False):
        highest = -1
        for y in range(j, -1, -1) if flipy else range(j + 1):
            coord = (x, y)
            height = grid[coord]
            if height > highest:
                visible.add(coord)
                highest = height
            if height == 9:
                break

for x in range(i + 1):
    for flipy in (True, False):
        highest = -1
        for y in range(j, -1, -1) if flipy else range(j + 1):
            coord = (y, x)
            height = grid[coord]
            if height > highest:
                visible.add(coord)
                highest = height
            if height == 9:
                break

print(len(visible))
