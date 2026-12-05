
class Solution:
    def f(self, nums: list[int], idx: int, s: list[int]):
        if idx == len(nums):
            self.ans.append(s.copy())
            return

        self.f(nums, idx + 1, s)

        s.append(nums[idx])
        self.f(nums, idx + 1, s)

        s.pop()

    def subsets(self, nums: list[int]) -> list[list[int]]:
        self.ans = []
        self.f(nums, 0, [])
        return self.ans
