# Pretty straightforward segment-overlap problem.
# On non-conditions, just update every segment
# On conditions, split the inside/outside condition,
# update inside segments, then merge segments using traditional alg
import re

PATTERN = re.compile(r'acc = (?:acc \+ (-?\d+)|(-?\d+) - acc)(?: if acc ([<>]) (-?\d+))?')
INF = float('inf')

cmds = []
with open('11.txt') as file:
  for line in file:
    cmds.append(PATTERN.fullmatch(line.strip()).groups())

def simple_update(segs, add, sub):
  if add is not None:
    k = int(add)
    return [(l + k, r + k, v) for l, r, v in segs]
  k = int(sub)
  return [(k - r, k - l, v) for l, r, v in reversed(segs)]

def clamp(segs, bot, top):
  ans = []
  for l, r, v in segs:
    if max(l, bot) <= min(r, top):
      ans.append((max(l, bot), min(r, top), v))
  return ans

def combine_segs(a, b):
  events = {}
  for l, r, v in a + b:
    events[l] = events.get(l, 0) + v
    events[r + 1] = events.get(r + 1, 0) - v
  ans, cur, points = [], 0, sorted(events)
  for i, k in enumerate(points):
    cur += events[k]
    if i + 1 < len(points):
      if ans and ans[-1][2] == cur and ans[-1][1] == k - 1:
        # Merge
        ans[-1] = (ans[-1][0], points[i + 1] - 1, cur)
      else:
        # No overlap, final segment
        ans.append((k, points[i + 1] - 1, cur))
  return ans

segs = [(-INF, INF, 1)]
for add, sub, op, cond in cmds:
  if not op:
    segs = simple_update(segs, add, sub)
    continue
  cond = int(cond)
  inside, outside = ((-INF, cond - 1), (cond, INF)) if op == '<' else ((cond + 1, INF), (-INF, cond))
  inside = simple_update(clamp(segs, *inside), add, sub)
  outside = clamp(segs, *outside)
  segs = combine_segs(inside, outside)

print(sum(v for l, r, v in segs if l <= 2026 <= r))
