from math import sqrt, prod

# Distance formula between n-dimensional points
def dist(p1, p2):
    return sqrt(sum((a - b) ** 2 for a, b in zip(p1, p2)))

# Disjoint set find with path compression
def find(ds, id):
  par = id
  while ds[par] >= 0:
    par = ds[par]
  if par != id:
    ds[id] = par
  return par

# Disjoint set merge
def merge(ds, id1, id2):
  par1 = find(ds, id1)
  par2 = find(ds, id2)

  if par1 == par2:
    return

  if ds[par1] < ds[par2]:
    ds[par2] += ds[par1]
    ds[par1] = par2
  else:
    ds[par1] += ds[par2]
    ds[par2] = par1

def part1():
  points = []
  with open('8.txt', 'r') as file:
    for line in file:
      points.append(list(map(int, line.split(','))))

  # Sort by closest points
  dists = []
  for i in range(len(points)):
    for j in range(i + 1, len(points)):
      dists.append((dist(points[i], points[j]), i, j))
  dists.sort()
  
  # Merge closest points
  dists = dists[:1000]
  ds = [-1] * len(points)
  for _, id1, id2 in dists:
    merge(ds, id1, id2)

  # Multiply 3 largest sets
  return prod(list(map(lambda x: -x, sorted(ds)))[:3])

def part2():
  points = []
  with open('8.txt', 'r') as file:
    for line in file:
      points.append(list(map(int, line.split(','))))

  # Sort by closest points
  dists = []
  for i in range(len(points)):
    for j in range(i + 1, len(points)):
      dists.append((dist(points[i], points[j]), i, j))
  dists.sort()
  
  # Merge closest points
  ds = [-1] * len(points)
  for _, id1, id2 in dists:
    if len(list(filter(lambda x: x < 0, ds))) == 1:
      break
    ans = points[id1][0] * points[id2][0]
    merge(ds, id1, id2)
  return ans

print("PART 1")
print('-' * 10)
print(part1())
print("PART 2")
print('-' * 10)
print(part2())
