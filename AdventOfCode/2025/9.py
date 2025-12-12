def part1():
  points = []
  with open('9.txt', 'r') as file:
    for line in file:
      points.append(tuple(map(int, line.split(','))))

  ans = 0
  for i in range(len(points)):
    for j in range(i + 1, len(points)):
      w = abs(points[i][0] - points[j][0]) + 1
      h = abs(points[i][1] - points[j][1]) + 1
      ans = max(ans, w * h)

  return ans

def part2():
  points = []
  with open('9.txt', 'r') as file:
    for line in file:
      points.append(tuple(map(int, line.split(','))))
  points.append(points[0])
  
  # Precompute edges and reverse-sorted rectangles
  edges = [(points[i], points[i + 1]) for i in range(len(points) - 1)]
  rects = []
  for i in range(len(points)):
    for j in range(i + 1, len(points)):
      w = abs(points[i][0] - points[j][0]) + 1
      h = abs(points[i][1] - points[j][1]) + 1
      rects.append((w * h, points[i], points[j]))
  rects.sort(reverse=True)

  # Check rectangles until one fits inside the polygon
  for _, p1, p2 in rects:
    fits = True
    for e1, e2 in edges:
      if e1[0] == e2[0] and min(p1[0], p2[0]) < e1[0] < max(p1[0], p2[0]):
        # Vertical edge possibly inside rectangle
        miney, maxey = min(e1[1], e2[1]), max(e1[1], e2[1])
        minry, maxry = min(p1[1], p2[1]), max(p1[1], p2[1])
        if max(miney, minry) < min(maxey, maxry):
          fits = False
          break
      elif e1[1] == e2[1] and min(p1[1], p2[1]) < e1[1] < max(p1[1], p2[1]):
        # Horizontal edge possibly inside rectangle
        minex, maxex = min(e1[0], e2[0]), max(e1[0], e2[0])
        minrx, maxrx = min(p1[0], p2[0]), max(p1[0], p2[0])
        if max(minex, minrx) < min(maxex, maxrx):
          fits = False
          break
    if fits:
      w, h = abs(p1[0] - p2[0]) + 1, abs(p1[1] - p2[1]) + 1
      return w * h

print("PART 1")
print('-' * 10)
print(part1())
print("PART 2")
print('-' * 10)
print(part2())
