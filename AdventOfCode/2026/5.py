from sys import argv, setrecursionlimit
from re import findall
setrecursionlimit(100000)

with open('5.txt') as file:
  raw_cmds = findall(r"\[([^\[\]]*)\]", file.readline())
  cmds = []
  for raw in raw_cmds:
    if raw == 'bksp':
      cmds.append(lambda x: int(str(x)[:-1] or 0))
    elif raw == 'oct':
      cmds.append(lambda x: int(oct(x)[2:]))
    elif '->' in raw:
      l, r = raw.split('->')
      cmds.append(lambda x, l=l, r=r: int(str(x).replace(l, r)))
    elif raw.startswith('*'):
      cmds.append(lambda x, raw=raw: x * int(raw[1:]))
    elif raw.startswith('/'):
      cmds.append(lambda x, raw=raw: x // int(raw[1:]))
    else:
      cmds.append(lambda x, raw=raw: int(str(x) + raw))

def part1():
  # Simple sets of every 3 commands
  possible = set()
  for x in range(len(cmds)):
    for y in range(len(cmds)):
      for z in range(len(cmds)):
        possible.add(cmds[x](cmds[y](cmds[z](0))))

  return sum(possible)

def part2():
  # DFS that stops on already-found in given path
  def dfs(cur):
    for cmd in cmds:
      update = cmd(cur)
      if len(str(update)) < 5 and update not in vis:
        vis.add(update)
        dfs(update)

  vis = {0}
  dfs(0)
  return sum(vis)

if __name__ == "__main__":
  if len(argv) > 1 and argv[1] == "2":
    print(part2())
  else:
    print(part1())
