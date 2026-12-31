from collections import deque
class Solution:
    def orangesRotting(self, grid: list[list[int]]) -> int:
        n, m = len(grid), len(grid[0])
        
        grid_copy = grid.copy()
        
        fresh = 0
        queue = deque()
        
        for i in range(n):
            for j in range(m):
                if grid_copy[i][j] == 2:
                    queue.append((i, j))
                elif grid_copy[i][j] == 1:
                    fresh += 1
        minutes = 0
        
        while len(queue) != 0 and fresh > 0:
            minutes += 1
            
            total_rotten = len(queue)
            
            for _ in range(total_rotten):
                i, j = queue.popleft()
                for dx, dy in [(1, 0), (-1, 0), (0, 1), (0, -1)]:
                    new_i, new_j = i + dx, j + dy
                    if new_i < 0 or new_j < 0 or new_j >= m or new_i >= n:
                        continue
                    if grid_copy[new_i][new_j] == 0 or grid_copy[new_i][new_j] == 2:
                        continue
                    
                    fresh -= 1
                    grid_copy[new_i][new_j] = 2
                    queue.append((new_i, new_j))
        if fresh > 0:
            return -1
        return minutes
    