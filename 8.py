import hashlib
import math
import sys
from collections import Counter
sys.setrecursionlimit(10**6)

with open('8.txt', mode='r') as f:
    text = f.read().strip().split('\n')

boxes = []
for t in text:
    box = list(map(int, t.split(',')))
    boxes.append(box)

distances = list[tuple[int, int, int]]()
for i in range(len(boxes)):
    for j in range(len(boxes)):
        if i == j or i > j: continue
        boxI = boxes[i]
        boxJ = boxes[j]

        distances.append((i, j, math.sqrt(math.fsum((x - y) ** 2 for x, y in zip(boxI, boxJ)))))

distances = sorted(distances, key=lambda d: d[2])

# part 1
unused = set(range(len(boxes)))
circuits = list[set[int]]()

count = 1

for i, j, _ in distances:
    iCir = None
    jCir = None
    for c in circuits:
        if i in c:
            iCir = c
        if j in c:
            jCir = c

    if iCir == None and jCir == None:
        circuits.append({i, j})

    elif iCir == None and jCir != None:
        jCir.add(i)

    elif iCir != None and jCir == None:
        iCir.add(j)

    elif iCir == jCir:
        count += 1
        continue

    else:
        circuits.remove(iCir)
        circuits.remove(jCir)
        circuits.append(iCir.union(jCir))

    count += 1

    if i in unused: unused.remove(i)
    if j in unused: unused.remove(j)
    if len(unused) == 0 and len(circuits) == 1:
        print('Part 2:', boxes[i][0] * boxes[j][0])
        exit()

    if count == 1000:
        sizes = sorted([len(c) for c in circuits], reverse=True)
        print('Part 1:', math.prod(sizes[:3]))