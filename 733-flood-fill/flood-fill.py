class Solution:
    def dfs(self, vis: list[list[int]], i: int, j: int):
        if i < 0 or i >= len(vis) or j < 0 or j >= len(vis[0]):
            return
        if vis[i][j] != self.initial:
            return
        
        vis[i][j] = self.c

        for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
            self.dfs(vis, i + dx, j + dy)
        
    def floodFill(self, image: list[list[int]], sr: int, sc: int, color: int) -> list[list[int]]:
        if color == image[sr][sc]:
            return image

        vis = image.copy()

        self.c = color
        self.initial = vis[sr][sc]
        self.dfs(vis, sr, sc)
        return vis