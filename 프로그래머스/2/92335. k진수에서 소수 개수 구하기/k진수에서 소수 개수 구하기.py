def convert(n, k):
    result = ''
    
    while n > 0:
        result += str(n % k)
        n = n // k
    
    return result[::-1]

def is_prime(n):
    if n < 2:
        return False
    
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True

def solution(n, k):
    answer = 0
    num = convert(n,k)
    di = num.split('0')
    
    for d in di:
        if d == '':
            continue
        int_d = int(d)
        
        if is_prime(int_d):
            answer += 1
    print(di)
    
    return answer