from sys import argv
from bisect import bisect_right

def part1():
  # Feels *incredibly* easy but I feel like part 2 is going
  # to be extrapolating this pattern for some arbitrarily
  # large number, stopping building the full string

  with open('8.txt') as file:
    seed = file.readline().split(':')[1].strip()
    start = int(file.readline().split(':')[1])
    long = int(file.readline().split(':')[1])

  i = 0
  while len(seed) < start + long:
    seed = seed + seed[i:i+i+1][::-1]
    i += 1

  return seed[start-1:start-1+long]

def part2():
  # Hahahahaha predicted again, gotta solve the pattern now.
  # First thought is to build top-down by extrapolating sources.
  # Yes I think for each final index, work backwards to its source letter.

  with open('8.txt') as file:
    seed = file.readline().split(':')[1].strip()
    start = int(file.readline().split(':')[1]) + 100000000000000
    long = int(file.readline().split(':')[1])

  # Track length after each segment
  # This could probably be solved without this storage but I'll keep it simple
  i = 1
  segs = [len(seed) + i]
  while segs[-1] < start + long:
    i += 1
    segs.append(segs[-1] + i)

  # For each letter, backtrack to its source. Segs is 14M, not too bad
  ans = []
  for i in range(long):
    nth = start + i - 1
    while nth >= len(seed):
      seg = bisect_right(segs, nth)
      chunk_start = segs[seg] - seg - 1
      offset = nth - chunk_start
      nth = 2 * (seg + 1) - 2 - offset
    ans.append(seed[nth])

  return ''.join(ans)

if __name__ == "__main__":
  if len(argv) > 1 and argv[1] == "2":
    print(part2())
  else:
    print(part1())
