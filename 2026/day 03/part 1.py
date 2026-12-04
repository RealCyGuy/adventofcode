from utils.api import get_input

inp = get_input(3)
grid = inp.splitlines()

count = 0
for y, line in enumerate(grid):
    for x, char in enumerate(line):
        if char == "#":
            for x2 in range(x + 1, len(line)):
                if line[x2] == "#":
                    length = x2 - x
                    try:
                        if grid[y + length][x] == "#" and grid[y + length][x2] == "#":
                            count += 1
                    except IndexError:
                        pass

print(count)
