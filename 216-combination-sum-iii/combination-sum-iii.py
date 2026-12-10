class Solution:
    def f(self, idx: int = 0, tot: int = 0, sub: list[int] = []):
        arr = self.arr
        t = self.target
        k = self.k

        if len(sub) == k and tot == t:
            self.ans.append(sub.copy())
            return

        if idx >= len(arr) or tot > t or len(sub) > k:
            return
        
        self.f(idx + 1, tot, sub)
        sub.append(arr[idx])
        self.f(idx + 1, tot + arr[idx], sub)
        sub.pop()

    def combinationSum3(self, k: int, n: int) -> list[list[int]]:
        arr = []
        for i in range(1, 10):
            arr.append(i)
        max_sum = 0
        for i in range(9 - k, 9):
            max_sum += arr[i]
        if max_sum < n:
            return []
        self.arr = arr
        self.ans = []
        self.target = n
        self.k = k

        self.f()
        return self.ans
        