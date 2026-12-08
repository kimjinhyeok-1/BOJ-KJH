"""
1. 대륙을 나누고 해당 대륙에 해당하는 좌표들도 리스트에 저장
2. 각 대륙의 모든 좌표들을 큐에 넣고 bfs 돌리기
3. 만약 같은 대륙이 나온다면 넘어가기, 방문 안했는데 바다면 +1
4. 돌다가 다른 대륙이 나오면 최솟값 갱신 
"""
import sys
from collections import deque
input = sys.stdin.readline

N = int(input())
d = [(1,0),(-1,0),(0,1),(0,-1)]
maps = [list(map(int, input().split())) for _ in range(N)]
label = [[0] * N for _ in range(N)]
count = 0
isIsland = []
answer = 10 ** 18

for r in range(N):
    for c in range(N):
        if maps[r][c] == 1 and label[r][c] == 0:
            temp = [(r,c)]
            count += 1
            label[r][c] = count
            q = deque([(r,c)])
            while q:
                rr, cc = q.popleft()
                for dr, dc in d:
                    nr, nc = rr + dr, cc + dc
                    if not (0<=nr<N and 0<=nc<N):
                        continue
                    if maps[nr][nc] == 1 and label[nr][nc] == 0:
                        label[nr][nc] = count
                        temp.append((nr,nc))
                        q.append((nr,nc))
            isIsland.append(temp)

for i in range(1, count +1):
    visited = [[-1] * N for _ in range(N)]
    for r, c in isIsland[i-1]:
        visited[r][c] =0

    q = deque(isIsland[i-1])
    while q:
        r, c = q.popleft()
        for dr, dc in d:
            nr, nc = r+dr, c+dc
            if not (0<=nr<N and 0<=nc<N):
                continue
            elif visited[nr][nc] != -1:
                continue
            elif maps[nr][nc] == 0:
                visited[nr][nc] = visited[r][c] + 1
                q.append((nr,nc))
            else:
                answer = min(answer, visited[r][c]) 

print(answer)