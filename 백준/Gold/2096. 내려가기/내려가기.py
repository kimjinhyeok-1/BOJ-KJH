import sys
input = sys.stdin.readline

N = int(input())
grid = [list(map(int, input().split())) for _ in range(N)]

mi1,mi2,mi3 = grid[0]
ma1,ma2,ma3 = grid[0]

for a,b,c in grid[1:]:
    mi1,mi2,mi3 = [
        a + min(mi1,mi2),
        b + min(mi1,mi2,mi3),
        c + min(mi2,mi3)
    ]
    ma1,ma2,ma3 = [
        a + max(ma1,ma2),
        b + max(ma1,ma2,ma3),
        c + max(ma2,ma3)
    ]


print(max(ma1,ma2,ma3), min(mi1,mi2,mi3))