"""
이중 for 문으로 모두 도는거는 32억번이므로 무리
각 건물마다 나를 볼 수 있는 건물 개수를 구하기 -> stack 이용
    1. 만약 스택이 비어있다면 추가하고 continue
    2. 만약 스택이 비어있지 않고 마지막 숫자가 나보다 작으면 모두 지우기 -> while문 이용
    3. 다 줄였으면 남아있는 스택 길이 만큼 answer에 추가하고 내 숫자 stack에 추가
"""

import sys
input = sys.stdin.readline

N = int(input())

# 스택 만들기
stack = []
answer = 0

for _ in range(N):
    building = int(input())
    
    # 스택이 비어있으면 추가하고 continue
    if not stack:
        stack.append(building)
        continue

    # 스택이 차있고 마지막 숫자가 나보다 작으면 모두 없애기 (어차피 날 못볼거니)
    while stack and stack[-1] <= building:
        stack.pop()
    
    # 날 볼 수 있는 빌딩만 남았으니 결과에 스택 길이 더하기
    answer += len(stack)

    # 스택에 나 넣고 다음으로 옮기기
    stack.append(building)

print(answer)