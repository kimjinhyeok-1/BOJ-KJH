import sys
input = sys.stdin.readline

N = int(input())
answer = 0
plus = []
minus = []

for _ in range(N):
    x = int(input())
    if x > 0:
        plus.append(x)
    else:
        minus.append(x)

plus.sort(key = lambda x: (-abs(x)))
minus.sort(key = lambda x: (-abs(x)))

for i in range(0, len(plus),2):
    if i+1 < len(plus):
        if plus[i] == 1 or plus[i+1] == 1:
            answer = answer + plus[i] + plus[i+1]
        else:
            answer += plus[i] * plus[i+1]
            
    else:
        answer += plus[i]

for j in range(0,len(minus),2):
    if j+1 < len(minus):
        answer += minus[j] * minus[j+1]
    else:
        answer += minus[j]

print(answer)