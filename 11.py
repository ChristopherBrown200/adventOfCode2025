from collections import defaultdict
from functools import cache

with open('11.txt', mode='r') as f:
    text = f.read().strip().split('\n')

graph = defaultdict(list)

for line in text:
    origin = line[:3]
    destinations = line[4:].split()
    graph[origin].extend(destinations)

@cache
def paths(a, b):
    if a == b:
        return 1
    return sum(paths(n, b) for n in graph[a])

# Part 1
print('Part 1:', paths('you', 'out'))

answer = (paths('svr', 'dac') * paths('dac', 'fft') * paths('fft', 'out')
            + paths('svr', 'fft') * paths('fft', 'dac') * paths('dac', 'out'))

print('Part 2:', answer)