class Solution:
    def minBitFlips(self, start: int, goal: int) -> int:
        num = start ^ goal

        ans = 0

        while num > 0:
            if num % 2 == 1:
                ans += 1
            num = num // 2
        return ans
        