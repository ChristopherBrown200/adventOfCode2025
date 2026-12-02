with open('12.txt', mode='r') as f:
    sections = f.read().strip().split('\n\n')

# part 1
answer = 0
warning = 0

shapes = sections[:-1]
presentAreas = []
for s in shapes:
    presentAreas.append(s.count('#'))

for tree in sections[-1].split('\n'):
    x, y = int(tree[:2]), int(tree[3:5])
    presents = list(map(int, tree.split()[1:]))

    minTree = sum(p * a for p, a in zip(presents, presentAreas))

    if minTree > x * y:
        continue

    if (x//3) * (y//3) >= sum(presents):
        answer += 1
    else:
        warning += 1


if warning == 0:
    print('Sucess:', answer)
else:
    print('Warning: This method for solving is my not be compatable with you input data.')
    print('Possible Answer:', answer)