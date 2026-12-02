from itertools import combinations
from z3 import Int, Optimize, Sum, sat

with open('10.txt', mode='r') as f:
    text = f.read().strip().split('\n')

answer1 = 0
answer2 = 0

for t in text:
    goalLights = [ l == '#' for l in t[1:t.index(']')]]
    goalJolts = list(map(int, t[t.index('{')+1:-1].split(',')))
    
    t = t[t.index(']')+2:]
    buttons = []
    
    while t[0] == '(':
        buttons.append(list(map(int, t[1:t.index(')')].split(','))))
        t = t[t.index(')')+2:]

    # Part 1
    best = len(buttons)
    solved = False
    for i in range(1, len(buttons)):
        buttonOrders = list(combinations(buttons, i))

        for orders in buttonOrders:
            currLights = [False] * len(goalLights)

            for button in orders:
                for light in button: currLights[light] = not currLights[light]

            if currLights == goalLights:
                best = i
                solved = True
                break
        if solved: break

    answer1 += best

    # Part 2
    presses = [Int(f'p{i}') for i in range(len(buttons))]

    opt = Optimize()
    for p in presses:
        opt.add(p >= 0)

    for c, target in enumerate(goalJolts):
        opt.add(Sum([presses[i] for i, b in enumerate(buttons) if c in b]) == target)

    opt.minimize(Sum(presses))

    if opt.check() == sat:
        answer2 += opt.model().eval(Sum(presses)).as_long()

print('Part 1:', answer1)
print('Part 2:', answer2)