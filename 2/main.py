import enum
import sys
import re
import math
from itertools import combinations
from collections import defaultdict, Counter, deque
from functools import cache
import copy
import time
from typing import final
from heapq import *
sys.setrecursionlimit(10**6)

# f = open("2/test_input.txt").read().strip() 
f = open("2/input.txt").read().strip() # Overrides test input :)

# # # # # # # # # # # #
#  PROCESS INPUT HERE #
# # # # # # # # # # # #


W = [l for l in f]
P = ['r','o','y','g','b','v']
PAT = {p: i for i, p in enumerate(P)}
    
def cost(a, b):
    return (PAT[b] - PAT[a] if PAT[b] > PAT[a] else (PAT[b] + 6) - PAT[a])

result = 0
STAT_ST_TIME = time.perf_counter()
# # # # # # # # # # # #
#  START PART 1 HERE! #
# # # # # # # # # # # #
result += cost('r', W[0])
for i in range(0, len(W)-1):
    # print(cost(W[i], W[i+1]), W[i], W[i+1])
    result += cost(W[i], W[i+1])

# # # # # # # # # # # #
#  STOP PART 1 HERE!  #
# # # # # # # # # # # #
STAT_EN_TIME = time.perf_counter() 
STAT_VR_ELAPSEDTIME = (STAT_EN_TIME - STAT_ST_TIME)*1000.0
print(f'[STAT TIME P1] Part 1 took [{STAT_VR_ELAPSEDTIME:.6f}] ms')
print("CH1: ",str(result), end='\n\n')
# RESULT: 


######################################################################## Challenge 2
result = 0
STAT_ST_TIME = time.perf_counter() 
# # # # # # # # # # # #
#  START PART 2 HERE! #
# # # # # # # # # # # #
C = Counter(W)
pos = 'r'
# print(C)
while(C.total() > 0):
    for i in range(6):
        best_i = PAT[pos] - i if PAT[pos] - i >= 0 else (PAT[pos] - i) + 6
        best = P[best_i]
        # print(pos, best, cost(pos, best))
        if best in C and C[best] > 0:
            result += cost(pos, best)
            # print(pos, best, cost(pos, best))
            C.subtract(best)
            pos = best
            break
            

# # # # # # # # # # # #
#  STOP PART 2 HERE!  #
# # # # # # # # # # # #
STAT_EN_TIME = time.perf_counter() 
STAT_VR_ELAPSEDTIME = (STAT_EN_TIME - STAT_ST_TIME)*1000.0
print(f'[STAT TIME P2] Part 2 took [{STAT_VR_ELAPSEDTIME:.6f}] ms')
print("CH2: ",str(result), end='\n\n')
# RESULT: