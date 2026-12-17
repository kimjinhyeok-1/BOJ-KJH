import sys
input = sys.stdin.readline

N,M = map(int, input().split())

guitar = list(map(int, input().split()))
answer = sum(guitar)
l = max(guitar)
r = sum(guitar)

while l < r:
    mid = (l + r) // 2
    blue_sum = 0
    blue_count = 1

    for g in guitar:
        if blue_sum + g > mid:
            blue_count += 1
            blue_sum = g
        else:
            blue_sum += g
    
    if blue_count > M:
        l = mid + 1
    
    else:
        r = mid

print(l)