"""
1. 함수 결과에서 r행 c열 값이 k인지 확인하고 맞으면 시간 출력
2. 행 열 길이 비교해서 R인지 C인지 구분하기
3. 각각 수행한 뒤 결과 내뱉는 함수 작성 
"""
import sys
from collections import defaultdict
input = sys.stdin.readline

r, c, k = map(int, input().split())
grid = [list(map(int,input().split())) for _ in range(3)]
time = 0

def R(grid):
    temp = [[] for _ in range(len(grid))]
    max_row = 0
    for i,row in enumerate(grid):
        d = defaultdict(int)
        for x in row:
            if x != 0:
                d[x] += 1
        pairs = sorted(d.items(), key=lambda x:(x[1],x[0]))
        for num, times in pairs:
            temp[i].extend([num,times])
        temp[i] = temp[i][:100]
        max_row = max(max_row, len(temp[i]))

    for t in temp:
        t.extend([0] * (max_row - len(t)))

    return temp

def C(grid):
    turned = [list(x) for x in zip(*grid)]           # 뒤집기
    result = R(turned)                               # 행 계산
    return [list(x) for x in zip(*result)]           # 다시 뒤집기

while time <= 100:
    len_r = len(grid)
    len_c = len(grid[0])

    if 0<= r-1 < len_r and 0<= c-1 < len_c and grid[r-1][c-1] == k:
        print(time)
        break

    if len_r >= len_c:
        grid = R(grid)
    else:
        grid = C(grid)

    time += 1
else:
    print(-1)