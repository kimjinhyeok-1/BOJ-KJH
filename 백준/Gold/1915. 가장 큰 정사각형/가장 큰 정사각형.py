def solution(n, m, boards):
    answer = 0
    board = []
    dp = [[0] * m for _ in range(n)]
    for boa in boards:
        temp = list(map(int, boa))
        board.append(temp)
    for r in range(n):
        if board[r][0] == 1:
        	dp[r][0] = 1
    for c in range(m):
        if board[0][c] == 1:
        	dp[0][c] = 1
    
    for r in range(1, n):
        for c in range(1, m):
            if board[r][c] == 1:
                dp[r][c] = min(dp[r-1][c], dp[r][c-1], dp[r-1][c-1]) + 1
    answer = max(map(max, dp))
    return answer ** 2


# ---- 입출력 코드 ----
import sys as __cib_sys


def __cib_main():
    if 'solution' not in globals():
        raise NameError('__cib_nosolution')
    __cib_t = __cib_sys.stdin.buffer.read().split()
    __cib_n = len(__cib_t)
    __cib_P = [0]

    def __cib_tok():
        p = __cib_P[0]
        if p >= __cib_n:
            raise EOFError
        __cib_P[0] = p + 1
        return __cib_t[p]

    def __cib_many(n, f):
        p = __cib_P[0]
        if n < 0 or p + n > __cib_n:
            raise EOFError
        __cib_P[0] = p + n
        return list(map(f, __cib_t[p:p + n]))

    def __cib_more():
        return __cib_P[0] < __cib_n

    __cib_has = __cib_more

    def __cib_s(b):
        return b.decode()

    def __cib_f(r):
        return str(r)

    __cib_o = []
    try:
        __cib_v0 = int(__cib_tok())
        __cib_v1 = int(__cib_tok())
        __cib_v2 = __cib_many(__cib_v0, __cib_s)
    except Exception:
        raise RuntimeError('__cib_input') from None
    __cib_o.append(__cib_f(solution(__cib_v0, __cib_v1, __cib_v2)))
    if __cib_o:
        __cib_sys.stdout.write('\n'.join(__cib_o) + '\n')


__cib_main()
