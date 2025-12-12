def part1():
  ans = 0
  with open('2.txt', 'r') as file:
    ranges = list(map(lambda x: tuple(map(int, x.split('-'))), file.read().split(',')))
  for l, r in ranges:
    for i in range(l, r + 1):
      s = str(i)
      if len(s) % 2 == 0:
        half = len(s) // 2
        sl, sr = s[:half], s[half:]
        if sl == sr:
          ans += i
  return ans

def part2():
  ans = 0
  with open('2.txt', 'r') as file:
    ranges = list(map(lambda x: tuple(map(int, x.split('-'))), file.read().split(',')))
  for l, r in ranges:
    for i in range(l, r + 1):
      s = str(i)
      for rep in range(1, len(s) // 2 + 1):
        if len(s) % rep == 0:
          segments = {s[i:i+rep] for i in range(0, len(s), rep)}
          if len(segments) == 1:
            ans += i
            break

  return ans

print("PART 1")
print('-' * 10)
print(part1())
print("PART 2")
print('-' * 10)
print(part2())
