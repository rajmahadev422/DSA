class Solution:
    def asteroidCollision(self, asteroids: list[int]) -> list[int]:
        n = asteroids.__len__()
        stack = []
        for i in range(n):
            while stack.__len__() != 0 and stack[-1] > 0 and asteroids[i] < 0:
                if abs(stack[-1]) < abs(asteroids[i]):
                    stack.pop()
                else:
                    break
            if stack.__len__() != 0 and stack[-1] > 0 and asteroids[i] < 0:
                if abs(stack[-1]) == abs(asteroids[i]):
                    stack.pop()
                continue
            else:
                stack.append(asteroids[i])
        return stack