from sys import argv, setrecursionlimit
from collections import deque
import heapq
setrecursionlimit(100000)

deltas = [(-1, 0), (1, 0), (0, -1), (0, 1)]

mazes = []
with open('10.txt') as file:
  maze = []
  for line in file:
    if line.strip():
      maze.append(list(line.strip()))
    else:
      mazes.append(maze)
      maze = []
  mazes.append(maze)

def solve(maze):
  r, c = len(maze), len(maze[0])
  robots = [(y, x) for y in range(r) for x in range(c) if maze[y][x] == '@']

  costs = 0
  for robot in robots:
    bfs = deque({(*robot, 0)})
    while bfs:
      y, x, cost = bfs.popleft()
      for dy, dx in deltas:
        ny, nx = y + dy, x + dx
        # No bounds checking because bounds exist on all inputs
        if maze[ny][nx] == '.':
          maze[ny][nx] = '#'
          bfs.append((ny, nx, cost + 1))
        elif maze[ny][nx] == 'S':
          costs += cost + 1
          bfs.clear()
  return costs

def solve_broadcast(maze):
  r, c = len(maze), len(maze[0])

  # Precompute distances to end
  away = [[-1] * c for y in range(r)]
  ends = [(y, x, 0) for y in range(r) for x in range(c) if maze[y][x] == 'S']
  vis = {(y, x) for y, x, _ in ends}
  bfs = deque(ends)
  while bfs:
    y, x, cost = bfs.popleft()
    away[y][x] = cost
    for dy, dx in deltas:
      ny, nx = y + dy, x + dx
      if (ny, nx) not in vis and maze[ny][nx] != '#':
        vis.add((ny, nx))
        bfs.append((ny, nx, cost + 1))

  start = tuple([(y, x) for y in range(r) for x in range(c) if maze[y][x] == '@'])
  start_dist = max(away[y][x] for y, x in start)

  # Dijkstra's with max distance to end
  best = {start: 0}
  pq = [(start_dist, 0, start)]
  while pq:
    _, cost, robots = heapq.heappop(pq)
    if cost > best[robots]:
      continue

    for dy, dx in deltas:
      robot_next = []
      for y, x in robots:
        ny, nx = y + dy, x + dx
        if maze[ny][nx] != '#':
          robot_next.append((ny, nx))
        else:
          # Blocked on this move, stay here
          robot_next.append((y, x))
      robot_next = tuple(robot_next)
      if all(maze[y][x] == 'S' for y, x in robot_next):
        # Success!
        return cost + 1
      if cost + 1 < best.get(robot_next, float('inf')):
        best[robot_next] = cost + 1
        next_dist = max(away[y][x] for y, x in robot_next)
        heapq.heappush(pq, (cost + 1 + next_dist, cost + 1, robot_next))

def part1():
  # Super easy, I'm guessing part 2 is move all robots
  cost = 1
  for maze in mazes:
    cost *= solve(maze)
  return cost

def part2():
  # Lol yep, gonna try a BFS tracking state of all robots
  # Too slow, going to add a distance heuristic for now, effectively Dijkstra's
  cost = 1
  for maze in mazes:
    cost *= solve_broadcast(maze)
  return cost

if __name__ == "__main__":
  if len(argv) > 1 and argv[1] == "2":
    print(part2())
  else:
    print(part1())
