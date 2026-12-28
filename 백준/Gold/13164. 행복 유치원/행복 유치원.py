import sys
input = sys.stdin.readline

N, K = map(int, input().split())
students = list(map(int, input().split()))
diffs = []

for i in range(N-1):
    diffs.append(students[i+1] - students[i])

diffs.sort(reverse=True)

print(sum(diffs[K-1:]))