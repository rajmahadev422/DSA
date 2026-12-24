class Solution:
    def jump(self, nums: list[int]) -> int:
        n = len(nums)

        dp = [float("inf")]*n
        dp[0] = 0

        for i in range(n):
            if dp[-1] != float("inf"):
                return dp[-1]
            for j in range(i + 1, i + nums[i] + 1):
                if j < n:
                    dp[j] = min(dp[j], dp[i] + 1)
        return dp[-1]