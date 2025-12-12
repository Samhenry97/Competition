from collections import defaultdict

def part1():
  ans = 0
  with open('7.txt', 'r') as file:
    lines = file.read().splitlines()

  rays = set()
  rays.add(lines[0].index('S'))
  for i in range(1, len(lines)):
    newrays = set()
    for ray in rays:
      if lines[i][ray] == '^':
        newrays.add(ray - 1)
        newrays.add(ray + 1)
        ans += 1
      else:
        newrays.add(ray)
    rays = newrays

  return ans

def part2():
  with open('7.txt', 'r') as file:
    lines = file.read().splitlines()

  rays = defaultdict(int)
  rays[lines[0].index('S')] = 1
  for i in range(1, len(lines)):
    newrays = defaultdict(int)
    for ray in rays:
      if lines[i][ray] == '^':
        newrays[ray - 1] += rays[ray]
        newrays[ray + 1] += rays[ray]
      else:
        newrays[ray] += rays[ray]
    rays = newrays

  return sum(rays.values())

print("PART 1")
print('-' * 10)
print(part1())
print("PART 2")
print('-' * 10)
print(part2())
