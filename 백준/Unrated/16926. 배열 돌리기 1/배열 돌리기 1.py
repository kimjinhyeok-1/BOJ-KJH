"""
    (i,i)를 temp에 넣고 돌려버리기 
    i의 범위는? 0 1 2 3 1까지 0 1 2 3 4 5면 2까지 -> 몫까지 
    (i,i) (i,M-i-1)
    (N-i-1,i) (N-i-1, M-i-1)
    Ex) N이 5이고 M이 4일 때 i는 0부터 1까지
    row = i ~ N-1-i
    col = i ~ M-1-i
"""
import sys
input = sys.stdin.readline

N, M, R = map(int, input().split())
r = min(N, M) // 2
grid = [list(map(int, input().split())) for _ in range(N)]

for _ in range(R):
    for i in range(r):
        temp = grid[i][i]
        # 1. 윗변
        for c in range(i,M-i-1):
            grid[i][c] = grid[i][c+1]
        # 2. 오른쪽 변
        for r in range(i, N-i-1):
            grid[r][M-i-1] = grid[r+1][M-i-1]
        # 3. 아랫변
        for c in range(M-i-1, i,-1):
            grid[N-i-1][c] = grid[N-i-1][c-1]
        # 4. 왼쪽 변
        for r in range(N-i-1, i, -1):
            grid[r][i] = grid[r-1][i]
        
        grid[i+1][i] = temp

for g in grid:
    print(*g)