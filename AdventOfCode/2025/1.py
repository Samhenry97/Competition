def part1():
  pos = 50
  count = 0
  with open('1.txt', 'r') as file:
    for line in file:
      d, amt = line[0], int(line[1:])
      if d == 'L':
        pos = (pos - amt) % 100
      else:
        pos = (pos + amt) % 100
      if pos == 0:
        count += 1
  return count

def part2():
  pos = 50
  count = 0
  with open('1.txt', 'r') as file:
    for line in file:
      d, amt = line[0], int(line[1:])
      delta = -amt if d == 'L' else amt
      wraps, new_pos = divmod(pos + delta, 100)
      
      # Count zero crossings
      if pos == 0 and wraps < 0:
        count += max(0, abs(wraps) - 1)
      elif wraps > 0:
        count += wraps
      elif wraps < 0:
        count += abs(wraps) + (1 if new_pos == 0 else 0)
      else:
        count += 1 if new_pos == 0 else 0
      
      pos = new_pos
  return count

print("PART 1")
print('-' * 10)
print(part1())
print("PART 2")
print('-' * 10)
print(part2())
