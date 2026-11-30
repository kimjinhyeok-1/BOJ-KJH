"""
먼저 큰 문제를 작은 문제로 바꿀 수 있으니깐 dp를 떠올리자
현재 상황을 고려해서 2차원 dp 짜기
1. 점화식 세우기
    dp[0][i] -> i 번째에서 위를 선택했을 때 최대 비용
    그 전에서 아래 선택
    두번 전에서 아래 선택
    두번 전에서 위 선택

    세가지 중에서 max 값이랑 현재 값 더해서 초기화
    dp[1][i] -> i 번째에서 아래를 선택했을 때 최대 비용

2. 초기값 설정
    i는 2부터 하는게 좋으니깐 1까지는 초기값 설정하고 for 문을 i는 2부터 돌리기
"""

import sys
input = sys.stdin.readline

T = int(input())

for _ in range(T):
    n = int(input())
    grid = [list(map(int, input().split())) for _ in range(2)]
    dp = [[0] * n for _ in range(2)]
    
    dp[0][0] = grid[0][0]
    dp[1][0] = grid[1][0]
    if n == 1:
        print(max(dp[0][0], dp[1][0]))
        continue
    dp[0][1] = grid[1][0] + grid[0][1]
    dp[1][1] = grid[0][0] + grid[1][1]
    
    for i in range(2, n):
        dp[0][i] = grid[0][i] + max(dp[1][i-1], dp[0][i-2], dp[1][i-2])
        dp[1][i] = grid[1][i] + max(dp[0][i-1], dp[0][i-2], dp[1][i-2])
    
    print(max(dp[0][n-1], dp[1][n-1]))