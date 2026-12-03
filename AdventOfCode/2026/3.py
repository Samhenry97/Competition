from sys import argv

def part1():
  # Brute force should be plenty fast, don't feel like optimizing lol
  with open('3.txt') as file:
    grid = [line.strip() for line in file]

  h, w = len(grid), len(grid[0])
  count = 0
  for y in range(h):
    for x in range(w):
      # Check each possibility for this top-left square
      top = min(h - y, w - x)
      for d in range(1, top):
        locs = [(y, x), (y + d, x), (y, x + d), (y + d, x + d)]
        if all(grid[cy][cx] == '#' for cy, cx in locs):
          count += 1

  return count

def part2():
  # Still brute force with deltas, I'm sure there's a faster way but should work
  with open('3.txt') as file:
    grid = [line.strip() for line in file]

  h, w = len(grid), len(grid[0])
  count = 0
  for y in range(h):
    for x in range(w):
      # Check each possibility for this top-left square + any rotation
      top = min(h - y, w - x)
      for d in range(1, top):
        for rot in range(min(x, h - y - 1 - d) + 1):
          locs = [(y, x)]
          locs.append((locs[-1][0] + rot, locs[-1][1] + d))
          locs.append((locs[-1][0] + d, locs[-1][1] - rot))
          locs.append((locs[-1][0] - rot, locs[-1][1] - d))
          if all(0 <= cy < h and 0 <= cx < w for cy, cx in locs) and all(grid[cy][cx] == '#' for cy, cx in locs):
            count += 1

  return count

if __name__ == "__main__":
  if len(argv) > 1 and argv[1] == "2":
    print(part2())
  else:
    print(part1())
