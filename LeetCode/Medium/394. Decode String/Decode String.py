class Solution:
    def decodeString(self, s: str) -> str:
        cur = ""
        num = 0
        stack = []

        for ch in s:
            if ch.isdigit():
                num = num * 10 + int(ch)
            elif ch == "[":
                stack.append((cur, num))
                cur = "" 
                num = 0
            elif ch == "]":
                p_cur, p_num = stack.pop()
                cur = p_cur + cur * p_num
            
            else:
                cur += ch

        return cur