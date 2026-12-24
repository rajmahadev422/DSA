class Solution:
    def canJump(self, nums: list[int]) -> bool:
        max_i = 0
        for i in range(len(nums)):
            if i != len(nums) - 1 and nums[i] == 0 and max_i == i:
                return False
            max_i = max(max_i, i + nums[i])
        return True