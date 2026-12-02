from sys import argv
from collections import Counter
from math import prod

def part1():
  counter = Counter()
  with open('1.txt') as file:
    for line in file:
      if line:
        counter[int(line)] += 1
  return prod([x[0] for x in counter.most_common(3)])

def part2():
  counter = Counter()
  with open('1.txt') as file:
    for line in file:
      if line:
        counter[int(line)] += 1
  return prod([x[0] for x in counter.most_common()[-3:]])

if __name__ == "__main__":
  if len(argv) > 1 and argv[1] == "2":
    print(part2())
  else:
    print(part1())
