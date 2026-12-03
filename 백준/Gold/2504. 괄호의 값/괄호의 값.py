import sys
input = sys.stdin.readline

pair = {
    "]" : "[",
    ")" : "("
}

string = input().strip()
stack = []
temp = 1
answer = 0
no = False

for i, char in enumerate(string):
    prev = string[i-1] if i>0 else None

    if char == "(":
        temp *= 2
        stack.append(char)
    elif char == "[":
        temp *= 3
        stack.append(char)
    else:
        if not stack or stack[-1] != pair[char]:
            no = True
            break
        if prev == pair[char]:
            answer += temp
        if char == ")":
            temp //= 2
        elif char == "]":
            temp //= 3
        stack.pop()
        
if stack:
    no = True

if no:
    print(0)
else:
    print(answer)