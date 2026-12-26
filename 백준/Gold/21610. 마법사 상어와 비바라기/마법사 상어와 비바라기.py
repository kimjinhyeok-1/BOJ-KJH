"""
1. 구름 이동 (더하고 나눈 나머지도 구하기)  
    moved에 넣기 
2. moved 기준으로 칸에 물 1씩 증가
3. moved 기준으로 대각선 방향 확인해서 범위 벗어나지 않고 물이 0 아닌 칸만큼 추가
4. 모든 칸 중에서 물이 2 이상이고 moved에 포함되지 않으면 2줄이고 new_clouds에 넣고 cloud에 넣엊귀
"""

import sys
input = sys.stdin.readline

N, M = map(int, input().split())
waters = [list(map(int, input().split())) for _ in range(N)]
drr = [0, 0, -1, -1, -1, 0, 1, 1, 1]
dcc = [0, -1, -1, 0, 1, 1, 1, 0, -1]

clouds = [(N-1,0),(N-1,1),(N-2,0),(N-2,1)]
for _ in range(M):
    d, s = map(int, input().split())
    dr, dc = drr[d], dcc[d]

    # 1. moved에 옮긴 배열 넣어주기
    moved = set()
    for r, c in clouds:
        nr = (r + s * dr) % N
        nc = (c + s * dc) % N
        moved.add((nr,nc))
    
    # 2. moved 기준으로 물 하나씩 추가
    for r, c in moved:
        waters[r][c] += 1
    
    # 3. moved 기준으로 대각선 확인하고 배열안에 들어오는지, 물이 있는지 확인하고 물 추가
    for r, c in moved:
        cnt = 0
        for k in range(2,9,2):
            nr, nc = r + drr[k], c + dcc[k]
            if 0<= nr<N and 0<= nc < N and waters[nr][nc] >0:
                cnt += 1
        waters[r][c] += cnt

    # 4. new_clouds 만들고 격자 모든 칸 돌면서 물이 2 이상이고 moved에 없으면 담고 물 2 빼기
    new_clouds = []

    for r in range(N):
        for c in range(N):
            if waters[r][c] >= 2 and (r,c) not in moved:
                new_clouds.append((r,c))
                waters[r][c] -= 2
    
    clouds = new_clouds

ans = sum(map(sum, waters))
"""
for r in range(N):
    for c in range(N):
        ans += waters[r][c]
"""
print(ans)