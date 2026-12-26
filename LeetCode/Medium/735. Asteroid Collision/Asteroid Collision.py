class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        stack = []
        for nxt in asteroids:
            alive = True
            while alive and stack and stack[-1] > 0 and nxt < 0:
                if abs(stack[-1]) > abs(nxt):
                    alive = False
                elif abs(stack[-1]) <  abs(nxt):
                    stack.pop()
                elif abs(stack[-1]) == abs(nxt):
                    alive = False
                    stack.pop()
            if alive:
                stack.append(nxt)
            
        return stack