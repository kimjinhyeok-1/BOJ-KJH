# 일단 정렬 N log N

import sys
input = sys.stdin.readline

N = int(input())
chu = list(map(int, input().split()))
chu.sort()
is_True = True
S = 0

for w in chu:
    if w <= S + 1:
        S = S + w
    else:
        break

print(S+1)