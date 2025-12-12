def part1():
  ans = 0
  with open('3.txt', 'r') as file:
    grid = file.read().splitlines()
  for row in grid:
    found = False
    for s in range(9, 0, -1):
      if found:
        break
      i = row.find(str(s))
      if i != -1:
        for e in range(9, 0, -1):
          if str(e) in row[i+1:]:
            ans += s * 10 + e
            found = True
            break
  return ans

def part2():
  ans = 0
  with open('3.txt', 'r') as file:
    grid = file.read().splitlines()
  for row in grid:
    digits = []
    while len(digits) < 12:
      for d in range(9, 0, -1):
        end = -11 + len(digits)
        if end >= 0:
          end = len(row)
        i = row[:end].find(str(d))
        if i != -1:
          digits.append(str(d))
          row = row[i+1:]
          break
    print(int(''.join(digits)))
    ans += int(''.join(digits))
  return ans

print("PART 1")
print('-' * 10)
print(part1())
print("PART 2")
print('-' * 10)
print(part2())
