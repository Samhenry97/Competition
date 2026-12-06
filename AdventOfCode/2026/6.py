from sys import argv
from collections import defaultdict, deque

graph = defaultdict(list)
with open('6.txt') as file:
  for line in file:
    l, r = line.strip().split('-')
    for v in r.split(','):
      graph[l].append(v)
      graph[v].append(l)

def part1():
  # I'm thinking a BFS from every 2-degree node,
  # the last one should be the middle I think.
  # Also this is agnostic of edge direction so part 2
  # will probably have to do with that somehow

  # Set up BFS
  bfs = deque()
  vis = set()
  for k, v in graph.items():
    if len(v) <= 3:
      bfs.append(k)
      vis.add(k)

  # Spin till it's empty (obv requires correct input format)
  while bfs:
    cur = bfs.popleft()
    for adj in graph[cur]:
      if adj not in vis:
        vis.add(adj)
        bfs.append(adj)
    if len(bfs) == 0:
      return cur

def part2():
  # I think we get min distance from each point (1, 2, 3) to 2026 (manhattan)
  # and then find a point that aligns with all of those distances
  # by walking the diamond perimeter of the first point and looking for intersections.
  # Kinda like GPS triangulation but on grid. Mainly concerned
  # about multiple solutions but can always submit a few times 😆
  #
  # Followup after first solution, turns out it has 14 possibilities
  # so I'll further tune by finding one of the 14 that's exact with the starting points.
  # Feels messy so I'll be interested to see better solutions!

  def dist_graph(start):
    dist = {start: 0}
    bfs = deque({start})
    while bfs:
      cur = bfs.popleft()
      for adj in graph[cur]:
        if adj not in dist:
          dist[adj] = dist[cur] + 1
          bfs.append(adj)
    return dist

  def intersecting_points(points):
    (d1, y1, x1), *rest_points = sorted(points)
    ans = set()
    for dx in range(-d1, d1 + 1):
      rem = d1 - abs(dx)
      for y in (y1 + rem, y1 - rem):
        x = x1 + dx
        if all(abs(y - yi) + abs(x - xi) == di for di, yi, xi in rest_points):
          ans.add((y, x))
    return ans

  points = {'1': (47, 30), '2': (29, 59), '3': (56, 35)}
  dists = {p: dist_graph(p) for p in points}

  ans = intersecting_points([(dists[p]['2026'], y, x) for p, (y, x) in points.items()])

  # Narrow the 14 down with corners
  # Thinking about it now I could probably anchor the corners
  # and floodfill the coordinates but I'm too far along now
  for k, vs in graph.items():
      if len(ans) == 1:
        break
      if len(vs) == 2:
        corner_pos = intersecting_points([(dists[p][k], y, x) for p, (y, x) in points.items()])
        d = dist_graph(k)['2026']
        next_ans = {(y, x) for (y, x) in ans if any(abs(y - cy) + abs(x - cx) == d for (cy, cx) in corner_pos)}
        if next_ans:
          ans = next_ans

  return ans

if __name__ == "__main__":
  if len(argv) > 1 and argv[1] == "2":
    print(part2())
  else:
    print(part1())
