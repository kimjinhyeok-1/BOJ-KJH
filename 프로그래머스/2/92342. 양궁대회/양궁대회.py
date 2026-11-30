"""
천하제일 양궁 대회
라이언이 쏠 수 있는게 0부터 10까지고 최돼 n개 까지 쏠 수 있다.
10점부터 dfs 돌면서 채우기 
-> 다 채운 다음에 depth가 11이 되면 점수 확인하고 초기화
"""
def solution(n, apeach):
    lion = [0] * 11
    answer = []
    best_ans = 0
    # dfs 함수에서는 몇번 과녁을 처리하는지 depth랑 남아 있는 화살 개수 remain 두 개를 관리
    def dfs(depth, remain):
        nonlocal best_ans
        nonlocal answer
        # depth가 10이라면 완료가 되었다. 10이면 0점 처리하고 있음
        if depth == 10:
            # 0점 짜리에 남은 화살 전부 넣어주기
            lion[10] = remain
            
            # 점수 계산하기
            a_score = 0
            l_score = 0
            for i in range(11):
                if apeach[i] == 0 and lion[i] == 0:
                    continue
                elif apeach[i] >= lion[i]:
                    a_score += (10-i)
                else:
                    l_score += (10-i)
            diff = l_score - a_score
            if diff > best_ans:
                answer = lion.copy()
                best_ans = diff
            elif diff == best_ans and best_ans > 0:
                for i in range(10,-1,-1):
                    if lion[i] > answer[i]:
                        answer = lion.copy()
                        break
                    elif lion[i] < answer[i]:
                        break
            return
        for cnt in range(remain+1):
            lion[depth] = cnt
            dfs(depth + 1, remain-cnt)
            lion[depth] = 0
    
    dfs(0, n)
    if best_ans == 0:
        return [-1]
    return answer