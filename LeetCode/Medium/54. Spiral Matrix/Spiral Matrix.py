class Solution:
    def spiralOrder(self, matrix: list[list[int]]) -> list[int]:
        N = len(matrix)
        M = len(matrix[0])
        dr = [0, 1, 0, -1]
        dc = [1, 0, -1, 0]
        d = 0
        r, c = 0, 0
        answer = []
        visited = [[False] * M for _ in range(N)]
        visited[0][0] = True
        answer.append(matrix[0][0])

        while len(answer) < N * M:
            nr, nc = r + dr[d], c + dc[d]
            # 벗어났거나 이미 읽은 칸이면 오른쪽으로 꺾고 다시 계산
            if not (0 <= nr < N and 0 <= nc < M) or visited[nr][nc]:
                d = (d + 1) % 4
                nr, nc = r + dr[d], c + dc[d]

            r, c = nr, nc
            visited[r][c] = True
            answer.append(matrix[r][c])

        return answer