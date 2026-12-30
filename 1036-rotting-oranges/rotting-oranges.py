class Solution:
    def dfs(self, grid: list[list[int]], i: int, j: int, p: int):
        n, m = self.n, self.m
        if i < 0 or j < 0 or i >= n or j >= m or grid[i][j] == 0 or grid[i][j] == 2:
            return
        
        grid[i][j] = 2

        self.vis[i][j] = min(p, self.vis[i][j])
        # print(self.vis[i][j], p)
        if i + 1 < n:
            self.dfs(grid, i + 1, j, p+1)
        if i - 1 >= 0:
            self.dfs(grid, i - 1, j, p+1)
        if j + 1 < m:
            self.dfs(grid, i, j + 1, p+1)
        if j - 1 >= 0:
            self.dfs(grid, i, j - 1, p+1)
        
        grid[i][j] = 1

    def orangesRotting(self, grid: list[list[int]]) -> int:
        n, m = len(grid), len(grid[0])
        self.n = n
        self.m = m
        self.vis = [[float('inf') for _ in range(m)] for _ in range(n)] 

        for i in range(n):
            for j in range(m):
                if grid[i][j] == 2:
                    self.vis[i][j] = -1
                    if i + 1 < n:
                        self.dfs(grid, i + 1, j, 1)
                    if i - 1 >= 0:
                        self.dfs(grid, i - 1, j, 1)
                    if j + 1 < m:
                        self.dfs(grid, i, j + 1, 1)
                    if j - 1 >= 0:
                        self.dfs(grid, i, j - 1, 1)
                elif grid[i][j] == 0:
                    self.vis[i][j] = -1
        
        ans = 0

        for ele in self.vis:
            for e in ele:
                ans = max(e, ans)
        if ans == float('inf'):
            return -1
        return ans
        