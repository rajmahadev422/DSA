class Solution:
    def longestOnes(self, nums: list[int], k: int) -> int:
        i, c = 0, 0
        ans = 0
        for j in range(len(nums)):
            if nums[j] == 0:
                c += 1
            if c > k:
                if nums[i] == 0:
                    c -= 1
                i += 1
            if c <= k:
                ans = max(ans, (j - i) + 1)
        return ans