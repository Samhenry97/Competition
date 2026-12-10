from sys import argv, setrecursionlimit
from collections import deque
setrecursionlimit(100000)

# Where does each component connect to next?
line_deltas = {
  '|': [(-1, 0), (1, 0)],
  '-': [(0, -1), (0, 1)],
  'F': [(1, 0), (0, 1)],
  '7': [(0, -1), (1, 0)],
  'L': [(-1, 0), (0, 1)],
  'J': [(-1, 0), (0, -1)]
}

# Left, top, right, bottom
check_deltas = [(0, -1), (-1, 0), (0, 1), (1, 0)]

# For every 2-block combination (left, top, right, bottom), what goes here?
blocked_to_comp = {
  tuple(delta not in deltas for delta in check_deltas): comp
  for comp, deltas in line_deltas.items()
}
connected_to_comp = {
  tuple(delta in deltas for delta in check_deltas): comp
  for comp, deltas in line_deltas.items()
}

# Print times
times = {'|': 2, '-': 3, 'F': 5, '7': 7, 'L': 11, 'J': 13}

def state_from(grid, oy, ox, ny, nx):
  if not (0 <= ny < r and 0 <= nx < c):
    return True

  cell = grid[ny][nx]
  if cell == '#':
    return True
  elif cell == '.':
    return None

  for dy, dx in line_deltas[grid[ny][nx]]:
    if ny + dy == oy and nx + dx == ox:
      return False
  return True

def deduce_known(grid):
  change = True
  changed = set()
  while change:
    change = False
    for y in range(r):
      for x in range(c):
        if grid[y][x] == '.':
          # Attempt to solve for this space up/down - if 2 sides have connections / obstacles
          around = [state_from(grid, y, x, y + dy, x + dx) for dy, dx in check_deltas]
          blocked = tuple(s is True for s in around)
          connected = tuple(s is False for s in around)
          if sum(blocked) == 2 and blocked in blocked_to_comp:
            grid[y][x] = blocked_to_comp[blocked]
            changed.add((y, x))
            change = True
          elif sum(connected) == 2 and connected in connected_to_comp:
            grid[y][x] = connected_to_comp[connected]
            changed.add((y, x))
            change = True
  return changed

def undo_deduce(grid, changed):
  for y, x in changed:
    grid[y][x] = '.'

def valid_comp(grid, y, x, comp):
  opens = line_deltas[comp]
  for dy, dx in check_deltas:
    ny, nx = y + dy, x + dx
    inside = 0 <= ny < r and 0 <= nx < c
    cell = grid[ny][nx] if inside else '#'
    if cell == '.':
      continue
    want_open = False if cell == '#' else (-dy, -dx) in line_deltas[cell]
    if ((dy, dx) in opens) != want_open:
      return False
  return True

def comp_count(grid):
  comps = set(line_deltas.keys())
  return sum([sum([n in comps for n in row]) for row in grid])

def check_loop(grid, sy, sx):
  bfs = deque({(sy, sx, (sy, sx))})
  vis = {(sy, sx)}
  while bfs:
    y, x, origin = bfs.popleft()
    for dy, dx in line_deltas[grid[y][x]]:
      ny, nx = y + dy, x + dx
      if (ny, nx) == origin:
        continue
      ncell = grid[ny][nx]
      if ncell not in line_deltas or (-dy, -dx) not in line_deltas[ncell]:
        return False
      if (ny, nx) in vis:
        return len(vis)
      vis.add((ny, nx))
      bfs.append((ny, nx, (y, x)))
  return False

def wall_between(a, b):
  return (min(a, b), max(a, b))

def cost(grid):
  total = 0
  for y in range(r):
    for x in range(c):
      if grid[y][x] in times:
        total += times[grid[y][x]] * (1 + y + (x * 1000))
  return total

with open('9.txt') as file:
  grid = [list(line.strip()) for line in file]
r, c = len(grid), len(grid[0])

def part1():
  # Multiple passes to solve anything 2-way-blocked
  # I feel like part 2 is going to be solving the full grid, similar to day 7
  # Could also do this by just BFS'ing out when we change one
  # but multipass is quicker to code (just slower)
  deduce_known(grid)
  return cost(grid)

def part2():
  # Instead of guessing whole shapes (F, J, ...), track every wall between two
  # neighbouring cells: True = wire goes through, False = blocked, None = unknown
  cells = [(y, x) for x in range(c) for y in range(r) if grid[y][x] != '#']
  bfs = deque(cells)
  walls = {}
  cell_walls = {}
  for y, x in cells:
    cell_walls[(y, x)] = []
    for dy, dx in check_deltas:
      ny, nx = y + dy, x + dx
      if 0 <= ny < r and 0 <= nx < c and grid[ny][nx] != '#':
        wall = wall_between((y, x), (ny, nx))
        cell_walls[(y, x)].append(wall)
        walls[wall] = None
  # Track opposite ends of continuous wire
  other_end = {}
  # Track when we've completed everything
  open_count = 0

  def set_wall(wall, is_open):
    nonlocal open_count

    if walls[wall] is not None:
      return

    # Both cells on this wall changed, so re-check
    walls[wall] = is_open
    bfs.append(wall[0])
    bfs.append(wall[1])
    if not is_open:
      return

    # Opening a wall joins two pieces together. Grab each side's far end
    a, b = wall
    end_a = other_end.pop(a, a)
    end_b = other_end.pop(b, b)
    open_count += 1

    # Loop closed
    if end_a == b:
      return

    # The joined piece now runs from end_a to end_b
    other_end[end_a] = end_b
    other_end[end_b] = end_a

    # If the two ends are touching, opening the wall between them would
    # make a mini loop, so block it (unless it's the very last wall)
    closing = wall_between(end_a, end_b)
    if closing in walls and walls[closing] is None and open_count + 1 < len(cells):
      set_wall(closing, False)

  # Start with the traces we already know
  for y, x in cells:
    comp = grid[y][x]
    if comp in line_deltas:
      for dy, dx in check_deltas:
        wall = wall_between((y, x), (y + dy, x + dx))
        if wall in walls:
          set_wall(wall, (dy, dx) in line_deltas[comp])

  # Every cell has exactly 2 open walls. Keep rechecking any cell
  # next to a wall that changed until nothing's left to learn
  while bfs:
    cell = bfs.pop()
    wall_vals = [walls[wall] for wall in cell_walls[cell]]
    open_walls = wall_vals.count(True)
    unknown_walls = wall_vals.count(None)

    if unknown_walls == 0:
      continue

    if open_walls == 2:
      # Already full - block the rest
      for wall in cell_walls[cell]:
        if walls[wall] is None:
          set_wall(wall, False)
    elif open_walls + unknown_walls == 2:
      # Only 2 walls could be open - so both are
      for wall in cell_walls[cell]:
        if walls[wall] is None:
          set_wall(wall, True)

  # Turn the open walls back into wires
  for y, x in cells:
    connected = []
    for dy, dx in check_deltas:
      wall = wall_between((y, x), (y + dy, x + dx))
      connected.append(walls.get(wall) is True)
    grid[y][x] = connected_to_comp[tuple(connected)]

  return cost(grid)

def part2_slow():
  # OMW predicted yet again, going to run a DFS with looping guess -> deduce
  # until the full grid is solved!
  # Oof this was too slow but it does work :/ Need to re-think about this problem
  deduce_known(grid)
  wires = comp_count(grid)

  def dfs(y, x):
    nonlocal wires

    if y == len(grid):
      # HACK - I know from input that 0, 0 is a wire
      res = check_loop(grid, 0, 0)
      return res is not False and res == wires

    ny = y + 1 if x + 1 == len(grid[0]) else y
    nx = (x + 1) % len(grid[0])

    if grid[y][x] != '.':
      return dfs(ny, nx)

    # Attempt changing this point to any valid one
    for comp in line_deltas:
      if not valid_comp(grid, y, x, comp):
        continue

      grid[y][x] = comp
      changed = deduce_known(grid)
      wires += len(changed) + 1
      res = check_loop(grid, y, x)
      invalid = res is not False and res != wires

      if not invalid and dfs(ny, nx):
        return True
      undo_deduce(grid, changed)
      grid[y][x] = '.'
      wires -= len(changed) + 1

    return False

  dfs(0, 0)
  return cost(grid)

if __name__ == "__main__":
  if len(argv) > 1 and argv[1] == "2":
    print(part2())
  elif len(argv) > 1 and argv[1] == "2slow":
    print(part2_slow())
  else:
    print(part1())
