from collections import deque

def part1():
  ans = 0
  deltas = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
  with open('4.txt', 'r') as file:
    grid = file.read().splitlines()
  for y in range(len(grid)):
    for x in range(len(grid[y])):
      if grid[y][x] == '@':
        count = 0
        for dy, dx in deltas:
          ny, nx = y + dy, x + dx
          if 0 <= ny < len(grid) and 0 <= nx < len(grid[ny]):
            if grid[ny][nx] == '@':
              count += 1
        if count < 4:
          ans += 1
  return ans

def part2():
  ans = 0
  deltas = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
  with open('4.txt', 'r') as file:
    grid = file.read().splitlines()
  
  # Preprocess counts
  counts = []
  for y in range(len(grid)):
    counts.append([])
    for x in range(len(grid[y])):
      if grid[y][x] == '@':
        count = 0
        for dy, dx in deltas:
          ny, nx = y + dy, x + dx
          if 0 <= ny < len(grid) and 0 <= nx < len(grid[ny]):
            if grid[ny][nx] == '@':
              count += 1
        counts[y].append(count)
      else:
        counts[y].append(float('inf'))
    
  # Queue up removable
  queue = deque()
  for y in range(len(grid)):
    for x in range(len(grid[y])):
      if counts[y][x] < 4:
        counts[y][x] = float('inf')
        queue.append((y, x))

  # Remove while possible
  while queue:
    ans += 1
    y, x = queue.popleft()
    for dy, dx in deltas:
      ny, nx = y + dy, x + dx
      if 0 <= ny < len(grid) and 0 <= nx < len(grid[ny]):
        counts[ny][nx] -= 1
        if counts[ny][nx] < 4:
          counts[ny][nx] = float('inf')
          queue.append((ny, nx))

  return ans

print("PART 1")
print('-' * 10)
print(part1())
print("PART 2")
print('-' * 10)
print(part2())
