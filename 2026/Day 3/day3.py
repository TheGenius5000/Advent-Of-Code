import time

## Day 3 - Foggy Forest
## Average runtime: ~3.6 seconds

start_time = time.perf_counter()

with open(r"D:\GitHub\Advent-Of-Code\2026\Day 3\input.txt") as f:
  lines = [list(x) for x in f.read().splitlines()]

## Part 1
# Problem: Find all the squares of trees on a grid, squares having 4 trees in each of its corners.

# Solution: Iterate through the list and find all of these corners, finding matching diagonals first and going from there.

num_of_squares = 0

for y, line in enumerate(lines):
  for x, ch in enumerate(line):
    if ch != "#": continue
    diagx, diagy = x, y
    while True:
      diagx += 1
      diagy += 1
      if any([diagx >= len(line), diagy >= len(lines)]): break
      if lines[diagy][diagx] != "#": continue
      if any([lines[y][diagx] != "#", lines[diagy][x] != "#"]): continue
      num_of_squares += 1


print(num_of_squares)

## Part 2
# Problem: Find all the squares in the grid, including rotated ones.

# Solution: Lets store all the #s into a hashtable and figure out the vectors that make a square for them, between all of them.

trees = [(x, y) for y, line in enumerate(lines) for x, ch in enumerate(line) if ch == "#"]
trees_hash = set(trees)
ans2 = 0

for i, (x0, y0) in enumerate(trees):
  for x1, y1 in trees[i+1:]:
    if any([x1 < x0, y1 <= y0]): continue
    dx, dy = x1 - x0, y1 - y0
    x2, y2 = x0-dy, y0+dx
    if ((x2, y2) not in trees_hash): continue
    x3, y3 = x1-dy, y1+dx
    if ((x3, y3) not in trees_hash): continue
    ans2 += 1

print(ans2)

end_time = time.perf_counter()

print(f"{end_time-start_time} seconds")