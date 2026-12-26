"""
사진틀에 있는 학생들을 set으로 관리
** 추천 학생이 들어왔을 때 **
1. 사진틀에 있는 지 확인
    - 있다면 추천 수를 하나 늘려줌
    - 없다면 사진틀 길이를 확인
        1. 만약 사진틀 길이가 다 차있다면 삭제해야되는 사진 탐색
        2. 만약 사진틀 길이가 다 차있지 않다면 사진틀에 추가
2. 1번 반복하다가 끝나면 사진틀에 남아있는 사진들 출력

set 말고도 사진틀에 저장해야되는 정보들
1. 언제 들어왔는지 인덱스 값
2. 추천 횟수
"""
from collections import defaultdict
import sys

input = sys.stdin.readline

N = int(input())
M = int(input())
rec = list(map(int, input().split()))

# 저장 형태 학생 번호 -> [들어온 인덱스, 추천 횟수]
dic = defaultdict(list)

for i, re in enumerate(rec):
    if re in dic:
        dic[re][1] += 1
    else:
        if len(dic) == N:
            target = min(dic, key = lambda x: (dic[x][1], dic[x][0]))
            del dic[target]
            dic[re] = [i, 1]
        elif len(dic) < N:
            dic[re] = [i,1]

answer = []
for di in dic.keys():
    answer.append(di)

answer.sort()

print(*answer)