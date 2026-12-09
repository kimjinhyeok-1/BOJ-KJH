"""
항상 dp는 점화식 세우고 초깃값 설정하기가 모든 것이다.
dp[i] 1차원 dp 만으로 해결가능한가? -> 불가능
dp[i][s] -> i개의 숫자를 사용해서 s라는 값을 만드는 경우의 수
1. i-1번째 있는 수들을 전부 뽑아서 다음 수를 더하고 뺀뒤 0이상 20이하 인 것을 확인하고 i번째에 초기화
"""
import sys
input = sys.stdin.readline

N = int(input())
nums = [0] + list(map(int,input().split()))
dp = [[0] * 21 for _ in range(N+1)]

dp[1][nums[1]] = 1

for i in range(2,N):
    for s in range(21):
        # if dp[i-1][s] == 0: continue
        if s + nums[i] <= 20:
            dp[i][s+nums[i]] += dp[i-1][s]
        if s - nums[i] >= 0:
            dp[i][s-nums[i]] += dp[i-1][s]

print(dp[N-1][nums[N]])