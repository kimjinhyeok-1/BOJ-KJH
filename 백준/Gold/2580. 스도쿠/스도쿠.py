"""
스도쿠를 해결해보자!!!
접근: 구현 + 백트래킹
1. 0인 값들을 전부 찾아서 배열에 넣어주기
2. 처음 빈칸부터 넣고 검사함수 돌리기 (세로 가로 현재 속해 있는 3 X 3 배열)
3. 만약 검사 함수 통과하면 depth + 1 해서 다시 dfs 돌리기 
4. 만약 depth 넣었는데 1부터 9 다 실패하면 다시 원래로 돌아와서 0으로 설정하고 다음 값 돌리기
5. 돌리다가 depth 전부 차면 return True 하기
"""
import sys
input = sys.stdin.readline

grid = [list(map(int, input().split())) for _ in range(9)]
# 0인 (행, 열) 추가하는 빈 리스트 만들기
empty = []

for r in range(9):
    for c in range(9):
        if grid[r][c] == 0:
            empty.append((r,c))

# 가로, 세로, 3X3 세가지를 검사해주는 함수
def is_valid(r, c, num):
    # 1. 가로에 같은 값 있는지 확인
    for j in range(9):
        if grid[r][j] == num:
            return False
        
    # 2. 세로에 같은 값 있는지 확인
    for i in range(9):
        if grid[i][c] == num:
            return False
        
    # 3. 속해 있는 3X3 에 같은 값 있는지 확인
    # 3X3의 시작 행 열을 구하기 위해 몫 구하고 3 곱하기
    sr = (r // 3) * 3
    sc = (c // 3) * 3
    for i in range(sr, sr + 3):
        for j in range(sc, sc + 3):
            if grid[i][j] == num:
                return  False
    
    # 다 통과하면 return True
    return True

# dfs 함수를 만들기
def dfs(depth):
    # depth가 다 끝나면 
    if depth == len(empty):
        return True
    # 다음 비어 있는 행 열 값 가져오기
    r,c = empty[depth]
    
    # 해당 빈 곳에 1부터 9까지 넣어가면서 만약 유효한 값이라면 다음 빈 칸으로 넘어가기
    for num in range(1,10): 
        # 만약 유효한거면 ~ 이건 별도 함수 만들어서 관리
        if is_valid(r, c, num):
            # 만약 유효하면 해당 값을 num으로 바꾸고 다음 depth로 넘어가서 다음 빈칸 처리
            grid[r][c] = num

            # 만약 뒤에 처리가 되었다면 즉 최종 depth까지 가서 성공을 했다면 True 반환
            if dfs(depth + 1):
                return True

            # 만약 뒤에를 처리하고 있었는데 1부터 9까지 유효한 값이 없다면 다시 돌아와서 0으로 돌려주기
            grid[r][c] = 0
    
    # 1부터 9까지 유효한 값이 없다면 False를 반환해주기
    return False

dfs(0)

for row in grid:
    print(*row)