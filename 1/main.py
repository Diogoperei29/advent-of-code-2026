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

#f = open("1/test_input.txt").read().strip() 
f = open("1/input.txt").read().strip() # Overrides test input :)

# # # # # # # # # # # #
#  PROCESS INPUT HERE #
# # # # # # # # # # # #

IDS = [int(l) for l in f.split('\n')]

result = 1
STAT_ST_TIME = time.perf_counter()
# # # # # # # # # # # #
#  START PART 1 HERE! #
# # # # # # # # # # # #

C = Counter(IDS)
for id,_ in C.most_common(3):
    result *= id

# # # # # # # # # # # #
#  STOP PART 1 HERE!  #
# # # # # # # # # # # #
STAT_EN_TIME = time.perf_counter() 
STAT_VR_ELAPSEDTIME = (STAT_EN_TIME - STAT_ST_TIME)*1000.0
print(f'[STAT TIME P1] Part 1 took [{STAT_VR_ELAPSEDTIME:.6f}] ms')
print("CH1: ",str(result), end='\n\n')
# RESULT:


######################################################################## Challenge 2
result = 1
STAT_ST_TIME = time.perf_counter() 
# # # # # # # # # # # #
#  START PART 2 HERE! #
# # # # # # # # # # # #

Cr = Counter()
for x in C:
    Cr[x] = -C[x]

for id,_ in Cr.most_common(3):
    result *= id

# # # # # # # # # # # #
#  STOP PART 2 HERE!  #
# # # # # # # # # # # #
STAT_EN_TIME = time.perf_counter() 
STAT_VR_ELAPSEDTIME = (STAT_EN_TIME - STAT_ST_TIME)*1000.0
print(f'[STAT TIME P2] Part 2 took [{STAT_VR_ELAPSEDTIME:.6f}] ms')
print("CH2: ",str(result), end='\n\n')
# RESULT: