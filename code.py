#!/bin/python3

import os
from collections import deque

#
# Complete the 'truckTour' function below.
#
# The function is expected to return an INTEGER.
# The function accepts 2D_INTEGER_ARRAY petrolpumps as parameter.
#

def truckTour(petrolpumps):
    cycle, options, tank = deque(), deque(), 0
    for idx, (gas, dist) in enumerate(petrolpumps):
        cycle.append((idx, gas - dist))
        if gas > dist:
            options.append((idx, tank))
            tank = 0
        tank += gas - dist
    start, loss = options.popleft()
    # druge = tank + loss
    idx, gain = cycle.popleft()
    while idx != start:
        cycle.append((idx, gain))
        idx, gain = cycle.popleft()
    # idx == start
    tank = gain
    while cycle:
        idx, gain = cycle.popleft()
        tank += gain
        while tank < 0:
            if not options:
                return -1
            start, loss = options.popleft()
            tank -= loss
    return start

if __name__ == '__main__':
    fptr = open(os.environ['OUTPUT_PATH'], 'w')
    n = int(input().strip())
    petrolpumps = []
    for _ in range(n):
        petrolpumps.append(list(map(int, input().rstrip().split())))
    result = truckTour(petrolpumps)
    fptr.write(str(result) + '\n')
    fptr.close()
