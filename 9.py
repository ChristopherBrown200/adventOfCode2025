import hashlib
import math
import sys
from collections import Counter
from itertools import combinations
import shapely
sys.setrecursionlimit(10**6)

with open('9.txt', mode='r') as f:
    text = f.read().strip().split('\n')

reds = [tuple(map(int, t.split(','))) for t in text]

a1 = 0
a2 = 0
shape = shapely.Polygon(reds)

for (x1, y1), (x2, y2) in combinations(reds, 2):
    area = (abs(x1 - x2)+1) * (abs(y1 - y2)+1)

    if area > a1 : a1 = area

    if area > a2 and shape.contains(shapely.box(x1, y1, x2, y2)):
        a2 = area

print('Part 1:', a1)
print('Part 2:', a2)