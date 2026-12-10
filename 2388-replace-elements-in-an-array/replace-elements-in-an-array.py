class Solution:
    def arrayChange(self, nums: list[int], operations: list[list[int]]) -> list[int]:
        idx_map = dict()

        for i in range(0, len(nums)):
            idx_map[nums[i]] = i
        
        for [n, m] in operations:
            idx = idx_map[n]
            nums[idx] = m
            idx_map.pop(n)
            idx_map[m] = idx
        return nums