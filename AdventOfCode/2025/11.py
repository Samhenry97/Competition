from collections import deque
from functools import lru_cache

def part1():
  graph = {}
  with open('11.txt', 'r') as file:
    for line in file:
      node, edges = line.split(':')
      graph[node] = edges.strip().split()
  
  start = 'you'
  paths = 0
  q = deque()
  q.append(start)
  while len(q):
    node = q.popleft()
    for neighbor in graph[node]:
      if neighbor == 'out':
        paths += 1
      else:
        q.append(neighbor)

  return paths

graph = {}

@lru_cache(maxsize=None)
def dfs(node, dac, fft):
  ndac = dac or node == 'dac'
  nfft = fft or node == 'fft'

  if node == 'out':
    return 1 if ndac and nfft else 0

  return sum(dfs(neighbor, ndac, nfft) for neighbor in graph[node])

def part2():
  with open('11.txt', 'r') as file:
    for line in file:
      node, edges = line.split(':')
      graph[node] = edges.strip().split()
  
  return dfs('svr', False, False)

print("PART 1")
print('-' * 10)
print(part1())
print("PART 2")
print('-' * 10)
print(part2())
