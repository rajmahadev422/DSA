class Solution:
    def f(self, idx: int = 0, tot: int = 0, sub: list[int] = []):
        arr = self.arr
        t = self.target

        if idx >= len(arr) or tot > t:
            return
        if tot == t:
            self.ans.append(sub.copy())
            return
        sub.append(arr[idx])
        self.f(idx, tot + arr[idx], sub)
        sub.pop()
        self.f(idx + 1, tot, sub)

    def combinationSum(self, candidates: list[int], target: int) -> list[list[int]]:
        self.ans = []
        self.arr = candidates
        self.target = target
        self.f()
        return self.ans