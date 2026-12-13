MAX = 10**7

def solution(signals):
    answer = 0
    n = len(signals)
    
    for t in range(1, MAX):
        temp = 0
        for G, Y, R in signals:
            r = (t-1) % (G+Y+R)
            if G <= r < G + Y:
                temp += 1
        if temp == n:
            return t
        
    return -1