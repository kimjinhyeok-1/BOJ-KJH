"""
결국 최대 몇까지 가능한지를 보는거잖아
근데 문제는 N이 최대 100만이야 
"""
K, N = map(int, input().split())

answer = 0
lan = list(int(input()) for _ in range(K))

l = 1
r = 10 ** 32
while l < r:
    mid = (l + r) // 2
    count = 0
    for la in lan:
        count += la // mid
    
    if count >= N:
        l = mid + 1
        answer = max(answer, mid)
    else:
        r = mid

print(answer)