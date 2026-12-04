from utils.api import get_input

inp = get_input(3)
grid = inp.splitlines()

count = 0
for y, line in enumerate(grid):
    for x, char in enumerate(line):
        if char == "#":
            for y2 in range(y, len(grid)):
                line2 = grid[y2]
                for x2 in range(x + 1, len(line2)):
                    if line2[x2] == "#":
                        xdiff = x2 - x
                        ydiff = y2 - y
                        try:
                            if x - ydiff < 0 or x2 - ydiff < 0:
                                continue
                            if (
                                grid[y + xdiff][x - ydiff] == "#"
                                and grid[y2 + xdiff][x2 - ydiff] == "#"
                            ):
                                count += 1
                        except IndexError:
                            pass

print(count)
