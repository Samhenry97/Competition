from math import prod

def part1():
  ans = 0
  with open('6.txt', 'r') as file:
    lines = file.read().splitlines()
  
  ops = lines.pop().split()
  nums = list(map(
    lambda line: list(map(int, line.split())),
    lines
  ))
  
  for i, op in enumerate(ops):
    if op == '+':
      ans += sum(map(lambda line: line[i], nums))
    elif op == '*':
      ans += prod(map(lambda line: line[i], nums))

  return ans

def part2():
  ans = 0
  with open('6.txt', 'r') as file:
    lines = file.read().splitlines()
  
  nums = lines[:-1]
  ops = lines[-1]
  prob = []
  for i in range(len(ops)-1, -1, -1):
    num = ''.join([nums[j][i] for j in range(len(nums))])
    if num.strip():
      prob.append(int(num))
    if ops[i] == '+':
      ans += sum(prob)
      prob = []
    elif ops[i] == '*':
      ans += prod(prob)
      prob = []
  return ans

print("PART 1")
print('-' * 10)
print(part1())
print("PART 2")
print('-' * 10)
print(part2())
