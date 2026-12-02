from collections import defaultdict, Counter
from sys import argv

def part1():
  pattern = 'roygbv'
  dists = defaultdict(dict)
  for x in range(len(pattern)):
    for y in range(len(pattern)):
      if x < y:
        dists[pattern[x]][pattern[y]] = y - x
      else:
        dists[pattern[x]][pattern[y]] = len(pattern) - (x - y)

  cur = 0
  total = 0
  with open('2.txt') as file:
    for jump in file.readline().strip():
      change = dists[pattern[cur]][jump]
      total += change
      cur = (cur + change) % len(pattern)

  return total

def part2():
  frequencies = Counter()
  with open('2.txt') as file:
    frequencies.update(list(file.readline().strip()))

  # Longest jumps first
  pattern = 'rvbgyo'
  total = 0
  skip = 0
  for i, c in enumerate(pattern):
    if i > 0 and frequencies[c] > 0:
      total += len(pattern) - 1 - skip
      frequencies[c] -= 1
      skip = 0
    else:
      skip += 1
    total += frequencies[c] * len(pattern)

  return total + 1

if __name__ == "__main__":
  if len(argv) > 1 and argv[1] == "2":
    print(part2())
  else:
    print(part1())
