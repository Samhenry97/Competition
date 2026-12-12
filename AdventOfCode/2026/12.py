from sys import argv
from collections import deque
import heapq

INF = float('inf')

# Deltas and moving from edge to edge
L, T, R, B = range(4)
deltas = [(-1, 0), (1, 0), (0, -1), (0, 1)]
cross = {L: (0, -1, R), T: (-1, 0, B), R: (0, 1, L), B: (1, 0, T)}

# Load grids into recursive/mundane
rec, mun = {}, {}
with open('12.txt') as file:
  for line in file:
    line = line.strip()
    if line.startswith('Room'):
      name = line[6]
      rec[name], mun[name] = [], []
    elif line:
      if len(rec[name]) < len(line):
        rec[name].append(line)
      else:
        mun[name].append(line)
S = len(rec['T'])
M = S // 2

# Distance from every door to every other door in a mundane maze
def door_to_door(maze):
  doors = [(M, 0), (0, M), (M, S - 1), (S - 1, M)]
  dist = [[INF] * 4 for _ in range(4)]
  for l, start in enumerate(doors):
    seen = {start: 0}
    bfs = deque([start])
    while bfs:
      y, x = bfs.popleft()
      for dy, dx in deltas:
        ny, nx = y + dy, x + dx
        if 0 <= ny < S and 0 <= nx < S and maze[ny][nx] == '.' and (ny, nx) not in seen:
          seen[(ny, nx)] = seen[(y, x)] + 1
          bfs.append((ny, nx))
    for r, door in enumerate(doors):
      dist[l][r] = seen.get(door, INF)
  return dist

def levelup(template, child):
  # Upgrade the 4x4 table to the next one by running Dijkstra
  # from outer middle doors to others.
  outer = [(M, 0, L), (0, M, T), (M, S - 1, R), (S - 1, M, B)]

  dist = [[INF] * 4 for _ in range(4)]
  for l, start in enumerate(outer):
    best = {start: 0}
    pq = [(0, start)]
    while pq:
      cost, node = heapq.heappop(pq)
      if cost > best[node]:
        continue
      y, x, p = node
      d = child[template[y][x]]
      # Internal moves
      moves = [((y, x, q), d[p][q]) for q in range(4) if q != p and d[p][q] < INF]
      # Crossing step (cost 1)
      dy, dx, q = cross[p]
      if 0 <= y + dy < S and 0 <= x + dx < S:
        moves.append(((y + dy, x + dx, q), 1))
      for nxt, step in moves:
        if cost + step < best.get(nxt, INF):
          best[nxt] = cost + step
          heapq.heappush(pq, (cost + step, nxt))
    for r, end in enumerate(outer):
      dist[l][r] = best.get(end, INF)
  return dist

def solve(expansions):
  dists = {name: door_to_door(maze) for name, maze in mun.items()}
  for _ in range(expansions + 1):
    dists = {name: levelup(rec[name], dists) for name in rec}
  return dists['T'][L][R]

def part1():
  # Expand up using middles at every phase
  return solve(8)

def part2():
  # Yay no part 2!
  pass

if __name__ == "__main__":
  if len(argv) > 1 and argv[1] == "2":
    print(part2())
  else:
    print(part1())
