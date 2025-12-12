def part1():
  ans = 0
  with open('12.txt', 'r') as file:
    shapes = []
    shape = []
    pounds = []
    for line in file:
      if '#' in line:
        shape.append(line)
      elif line.strip() == '' and len(shape) > 0:
        shapes.append(shape)
        pounds.append(sum(line.count('#') for line in shape))
      elif 'x' in line:
        l, r = line.split(':')
        w, h = map(int, l.split('x'))
        pieces = list(map(int, r.split()))
        if (w // 3) * (h // 3) >= sum(pieces):
          # Guaranteed to fit with just 3x3
          ans += 1
        else:
          required = sum([pounds[i] * pieces[i] for i in range(len(pounds))])
          if (w * h) >= required:
            # Why don't we get here......???????
            print('need to place pieces 🤔')

  return ans

print("PART 1")
print('-' * 10)
print(part1())
