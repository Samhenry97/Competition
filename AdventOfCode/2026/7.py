from sys import argv, setrecursionlimit
from collections import defaultdict
from PIL import Image, ImageDraw
import re
import numpy as np
setrecursionlimit(100000)

RE_AT = re.compile(r"(\S+) is at ([+-]?\d+),([+-]?\d+)")
RE_FROM = re.compile(r"(\S+) is ([+-]?\d+),([+-]?\d+) from (\S+)")
RE_BETWEEN = re.compile(r"(\S+) is between (\S+) and (\S+)")

def part1():
  # Work backwards from SHOVEL and go from leaves up.
  # Probably safe to assume no cycles (hopefully lol)

  rules = defaultdict(list)
  pos = {}

  with open('7.txt') as file:
    for line in file:
      if match := RE_AT.search(line):
        point, x, y = match.groups()
        pos[point] = (int(x), int(y))
      elif match := RE_FROM.search(line):
        point, dx, dy, ref = match.groups()
        rules[point].append((int(dx), int(dy), ref))
      elif match := RE_BETWEEN.search(line):
        point, l, r = match.groups()
        rules[point].append((l, r))

  def build_tree(cur):
    if cur in pos:
      return pos[cur]

    for rule in rules[cur]:
      if len(rule) == 2:
        # Between
        (lx, ly), (rx, ry) = build_tree(rule[0]), build_tree(rule[1])
        pos[cur] = ((lx + rx) // 2, (ly + ry) // 2)
      else:
        # From
        dx, dy, ref = rule
        rx, ry = build_tree(ref)
        pos[cur] = (rx + dx, ry + dy)

    return pos[cur]

  goal = 'SHOVEL'
  build_tree(goal)
  return pos[goal]

def part2():
  # Hahahahaha they changed it to cyclical / duplicate as expected
  # I'm going to try multi-pass solving instead of DFS this time -
  # solve a rule then remove it whenever possible, looping until complete

  rules = defaultdict(list)
  pos = {}

  # Add every possible rule (implicit / inverse ones)
  with open('7.txt') as file:
    for line in file:
      if match := RE_AT.search(line):
        point, x, y = match.groups()
        pos[point] = (int(x), int(y))
      elif match := RE_FROM.search(line):
        point, dx, dy, ref = match.groups()
        dx_i, dy_i = int(dx), int(dy)
        rules[point].append(('from', dx_i, dy_i, ref))
        rules[ref].append(('from', -dx_i, -dy_i, point))
      elif match := RE_BETWEEN.search(line):
        point, l, r = match.groups()
        rules[point].append(('mid', l, r))
        rules[l].append(('inv', point, r))
        rules[r].append(('inv', point, l))

  # Track each point as an expression since we have cyclical rules
  # Expression = (sign, base, dx, dy) where p = sign * base + (dx, dy)
  goal = 'X'
  expr = {}
  seeded = set()

  while goal not in pos:
    before = (len(pos), len(expr), tuple(sorted(expr.items())))

    # Solve any possible expressions
    for p, (s, base, dx, dy) in list(expr.items()):
      if p not in pos and base in pos:
        bx, by = pos[base]
        pos[p] = (s * bx + dx, s * by + dy)

    for cur, cur_rules in list(rules.items()):
      if cur in pos:
        continue

      # If 2 midpoints share an endpoint then update the other position
      mids = [(r[0], r[1]) for k, *r in cur_rules if k == 'mid']
      for i, (a1, b1) in enumerate(mids):
        for a2, b2 in mids[i + 1:]:
          for u1, v1, u2, v2 in [(a1, b1, a2, b2), (b1, a1, b2, a2), (a1, b1, b2, a2), (b1, a1, a2, b2)]:
            if u1 == u2 and v1 != v2:
              if v1 in pos and v2 not in pos:
                pos[v2] = pos[v1]
              elif v2 in pos and v1 not in pos:
                pos[v1] = pos[v2]

      # Now go through rules and solve any known points along with new expressions
      for kind, *rule in cur_rules:
        match kind:
          case 'from':
            dx, dy, ref = rule
            if ref in pos:
              pos[cur] = (pos[ref][0] + dx, pos[ref][1] + dy)
              break
            if ref in expr and cur not in expr:
              s, b, bdx, bdy = expr[ref]
              expr[cur] = (s, b, bdx + dx, bdy + dy)
              break
            if cur in expr and ref not in expr:
              s, b, bdx, bdy = expr[cur]
              expr[ref] = (s, b, bdx - dx, bdy - dy)
              break

          case 'mid':
            l, r = rule
            if l in pos and r in pos:
              pos[cur] = ((pos[l][0] + pos[r][0]) / 2, (pos[l][1] + pos[r][1]) / 2)
              break
            if l in expr and r in expr and cur not in expr:
              s1, b1, x1, y1 = expr[l]
              s2, b2, x2, y2 = expr[r]
              if b1 == b2 and s1 == s2:
                expr[cur] = (s1, b1, (x1 + x2) / 2, (y1 + y2) / 2)
                break
              if b1 == b2 and s1 == -s2:
                pos[cur] = ((x1 + x2) / 2, (y1 + y2) / 2)
                break

          case 'inv':
            mid, p = rule
            if mid in pos and p in pos:
              pos[cur] = (2 * pos[mid][0] - pos[p][0], 2 * pos[mid][1] - pos[p][1])
              break

    # Add expressions for one endpoint missing
    for mid_node, mid_rules in list(rules.items()):
      if mid_node not in pos:
        continue
      mx, my = pos[mid_node]
      for kind, l, r in (x for x in mid_rules if x[0] == 'mid'):
        if l in expr and r not in expr and r not in pos:
          s, b, dx, dy = expr[l]
          expr[r] = (-s, b, 2 * mx - dx, 2 * my - dy)
        elif r in expr and l not in expr and l not in pos:
          s, b, dx, dy = expr[r]
          expr[l] = (-s, b, 2 * mx - dx, 2 * my - dy)

    # The trick! When stuck, reset expressions to a new midpoint
    after = (len(pos), len(expr), tuple(sorted(expr.items())))
    if after == before:
      seeded_one = False
      for mid_node, mid_rules in list(rules.items()):
        if mid_node not in pos:
          continue
        mx, my = pos[mid_node]
        for kind, l, r in (x for x in mid_rules if x[0] == 'mid'):
          if l not in pos and r not in pos and (mid_node, l, r) not in seeded:
            seeded.add((mid_node, l, r))
            expr = {l: (1, l, 0, 0), r: (-1, l, 2 * mx, 2 * my)}
            seeded_one = True
            break
        if seeded_one:
          break

  return pos.get(goal, 'Unknown')

def part2_linear_algebra():
  names, rows, bx, by = {}, [], [], []

  def idx(p):
    return names.setdefault(p, len(names))

  with open('7.txt') as f:
    for line in f:
      if m := RE_AT.search(line):
        p, x, y = m.groups()
        rows.append([(idx(p), 1.0)])
        bx.append(float(x))
        by.append(float(y))
      elif m := RE_FROM.search(line):
        p, dx, dy, ref = m.groups()
        rows.append([(idx(p), 1.0), (idx(ref), -1.0)])
        bx.append(float(dx))
        by.append(float(dy))
      elif m := RE_BETWEEN.search(line):
        p, l, r = m.groups()
        rows.append([(idx(p), 2.0), (idx(l), -1.0), (idx(r), -1.0)])
        bx.append(0.0)
        by.append(0.0)

  A = np.zeros((len(rows), len(names)))
  for r, terms in enumerate(rows):
    for c, val in terms:
      A[r, c] = val

  xs, _, _, _ = np.linalg.lstsq(A, bx, rcond=None)
  ys, _, _, _ = np.linalg.lstsq(A, by, rcond=None)
  return (xs[names['X']], ys[names['X']])

if __name__ == "__main__":
  if len(argv) > 1 and argv[1] == "2":
    print(part2())
  else:
    print(part1())
