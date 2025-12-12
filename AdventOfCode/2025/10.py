from collections import deque
import pulp

def part1():
  probs = []
  with open('10.txt', 'r') as file:
    for line in file:
      data = line.split()[:-1]
      goal = int(data[0][1:-1][::-1].replace('.', '0').replace('#', '1'), 2)
      switches = []
      for i in range(1, len(data)):
        switch = 0
        for idx in data[i][1:-1].split(','):
          switch |= 1 << int(idx)
        switches.append(switch)
      probs.append([goal, switches])
    
  ans = 0
  for goal, switches in probs:
    seen = {0}
    q = deque()
    q.append((0, 0))
    while len(q):
      state, moves = q.popleft()
      for switch in switches:
        new_state = state ^ switch
        if new_state in seen:
          # Avoid cycles
          continue

        seen.add(new_state)

        if new_state == goal:
          # Found the goal!
          ans += moves + 1
          q.clear()
          break

        q.append((new_state, moves + 1))
      
  return ans

# Had to research this one since I'm not super familiar with LP
def part2():
  probs = []
  with open('10.txt', 'r') as file:
    for line in file:
      data = line.split()[1:]
      goal = tuple(map(int, data[-1][1:-1].split(',')))
      jolts = []
      for i in range(len(data) - 1):
        jolt = map(int, data[i][1:-1].split(','))
        jolts.append(tuple(jolt))
      probs.append([goal, jolts])
    
  ans = 0
  for goal, jolts in probs:
    d = len(goal)
    m = len(jolts)

    # Build A as list of sets or a 2D array; here we'll just use sets.
    affects = [set(b) for b in jolts]

    # Define LP: minimize sum x_j
    prob = pulp.LpProblem("machine", pulp.LpMinimize)
    x = [pulp.LpVariable(f"x_{j}", lowBound=0, cat="Integer") for j in range(m)]

    # Objective: minimize total presses
    prob += pulp.lpSum(x)

    # Constraints: for each counter i, sum_{j with i in S_j} x_j == goal[i]
    for i in range(d):
        prob += pulp.lpSum(x[j] for j in range(m) if i in affects[j]) == goal[i]

    status = prob.solve(pulp.PULP_CBC_CMD(msg=False))
    if status != pulp.LpStatusOptimal:
        raise RuntimeError("No solution?")

    ans += sum(int(v.value()) for v in x)
      
  return ans

print("PART 1")
print('-' * 10)
print(part1())
print("PART 2")
print('-' * 10)
print(part2())
