"""
1. 시간마다 돌면서 치즈 녹이기 
2. 시간마다 바깥 공기를 확인 - 가장자리 (0,0) 에서 시작해서 bfs 돌리기
3. 이중 for문 돌면서 치즈가 나오면 4방향 돌면서 바깥공기인데 2개 이상 나온다? 그럼 지우기
    - 지울 좌표를 리스트에 넣어두고 끝나면 한번에 지우기
    - 만약 지울 좌표가 없다면 치즈가 없었다는 뜻이니깐 break하고 결과 출력
"""
import sys
from collections import deque
input = sys.stdin.readline

N,M = map(int, input().split())
grid = [list(map(int, input().split())) for _ in range(N)]
d = [(1,0),(-1,0),(0,1),(0,-1)]

answer = 0

def bfs(grid,r,c):
    visited = [[False] * M for _ in range(N)]
    q = deque([(r,c)])
    visited[r][c] = True

    while q:
        r,c = q.popleft()
        for dr, dc in d:
            nr, nc = r + dr, c + dc
            if not (0<=nr<N and 0<=nc<M):
                continue
            if not visited[nr][nc] and grid[nr][nc] == 0:
                visited[nr][nc] = True
                q.append((nr,nc))

    return visited

def check_air(fresh_air,r,c,grid):
    temp = 0
    for dr, dc in d:
        nr, nc = r + dr, c + dc
        if grid[nr][nc] == 0 and fresh_air[nr][nc]:
            temp += 1
    return temp

# 치즈가 없어질 때까지 계속 루프 돌기
while True:
    # 바깥 공기를 확인
    fresh_air = bfs(grid,0,0)
    # 없어질 치즈를 담는 리스트
    cheese = []

    # 이중 for 문으로 돌면서 4방향을 검사하고 바깥 공기가 두개 이상이면 cheese에 담기
    for r in range(N):
        for c in range(M):
            if grid[r][c] == 1 and check_air(fresh_air,r,c,grid) >= 2:
                cheese.append((r,c))
    
    if not cheese:
        print(answer)
        break

    for r,c in cheese:
        grid[r][c] = 0
    
    answer += 1
   