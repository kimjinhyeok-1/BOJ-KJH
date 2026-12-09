"""
테스트 케이스가 주어지고 해당 케이스 안에서 동전 개수랑 종류가 주어짐
예를 들어서 22원을 만들기 위해서 5, 7이 주어지면 DP로 풀면됨
dp[i]: i원을 만들 수 있는 경우의 수
dp[5]: 5원을 만들 수 있는 경우의 수
dp[i] = dp[i-5] + dp[i]
"""
import sys
input = sys.stdin.readline

T = int(input())
answer = []

for _ in range(T):
    N = int(input())
    coins = list(map(int, input().split()))
    M = int(input())

    dp = [0] * (M+1)
    dp[0] = 1

    for coin in coins:
        for i in range(coin, M+1):
            dp[i] += dp[i-coin]

    answer.append(dp[M])

for ans in answer:
    print(ans)