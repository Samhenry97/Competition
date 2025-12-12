from bisect import bisect

def part1():
  ans = 0
  ranges = []
  ingredients = []
  with open('5.txt', 'r') as file:
    for line in file:
      if '-' in line:
        ranges.append(tuple(map(int, line.split('-'))))
      elif line.strip():
        ingredients.append(int(line))
  
  # Consolidate ranges
  ranges.sort()
  rangepoints = []
  start = ranges[0][0]
  end = ranges[0][1]
  for l, r in ranges:
    if l > end:
      rangepoints.extend([start, end])
      start = l
      end = r
    else:
      end = max(end, r)
  rangepoints.extend([start, end])
  
  # Count ingredients whose insertion point isn't in a range
  print(rangepoints)
  for ingredient in ingredients:
    pos = bisect(rangepoints, ingredient)
    print(ingredient, pos)
    if pos % 2 != 0 or (pos > 0 and rangepoints[pos-1] == ingredient):
      ans += 1

  return ans

def part2():
  ans = 0
  ranges = []
  with open('5.txt', 'r') as file:
    for line in file:
      if '-' in line:
        ranges.append(tuple(map(int, line.split('-'))))
  
  # Consolidate ranges
  ranges.sort()
  start = ranges[0][0]
  end = ranges[0][1]
  for l, r in ranges:
    if l > end:
      ans += end - start + 1
      start = l
      end = r
    else:
      end = max(end, r)
  ans += end - start + 1

  return ans

print("PART 1")
print('-' * 10)
print(part1())
print("PART 2")
print('-' * 10)
print(part2())
