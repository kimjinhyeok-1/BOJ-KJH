import sys
input = sys.stdin.readline

N, K = map(int, input().split())
students = list(map(int, input().split()))
diffs = []

for i in range(N-1):
    diffs.append(students[i+1] - students[i])

answer = max(students) - min(students)

diffs.sort(reverse=True)
len_diffs = len(diffs)
x = sum(diffs[:K-1])

print(answer - x)