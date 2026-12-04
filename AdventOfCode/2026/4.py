from sys import argv

def part1():
  # Seems like a "minimum repeating pattern" while ignoring "?"
  # Going to loop from 1 to max and stop when finding a pattern
  total = 0
  with open('4.txt') as file:
    for line in file:
      line = line.strip()
      for rep in range(1, len(line) + 1):
        good = True
        for pos in range(rep):
          if len(set(line[pos::rep].replace('?', ''))) > 1:
            good = False
            break
        if good:
          total += rep
          break

  return total

def part2():
  # Um, same thing but less input? Roughly n^2 on input length
  with open('4.txt') as file:
    barcode = ''.join(line.strip() for line in file)

  for rep in range(1, len(barcode) + 1):
    good = True
    for pos in range(rep):
      if len(set(barcode[pos::rep].replace('?', ''))) > 1:
        good = False
        break
    if good:
      return rep

if __name__ == "__main__":
  if len(argv) > 1 and argv[1] == "2":
    print(part2())
  else:
    print(part1())
