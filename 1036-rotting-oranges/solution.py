from collections import deque
from typing import List, Optional
class Solution:
        def bfs(self,grid,visited,ROWS,COLS,q):
            directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
            ans=0

            while q:
                row, col,time = q.popleft()
                ans=max(ans,time)

                # Explore all 4 neighbors
                for dr, dc in directions:
                    nr, nc = row + dr, col + dc

                    if (0 <= nr < ROWS and 
                        0 <= nc < COLS and 
                        grid[nr][nc] == 1 and 
                        not visited[nr][nc]):  # Checks if the boolean value at this coordinate is False
                        
                        visited[nr][nc] = True
                        grid[nr][nc]=2
                        q.append((nr, nc,time+1))
            return ans

        def orangesRotting(self, grid: List[List[str]]) -> int:

            ROWS, COLS = len(grid), len(grid[0])
            visited = [[False for _ in range(COLS)] for _ in range(ROWS)]
            q = deque()

            # Add all rotten oranges to queue
            for r in range(ROWS):
                for c in range(COLS):
                    if grid[r][c] == 2:
                        q.append((r, c, 0))
                        visited[r][c] = True

            ans = self.bfs(grid, visited, ROWS, COLS, q)

            # Check if fresh orange still exists
            for r in range(ROWS):
                for c in range(COLS):

                    if grid[r][c] == 1:
                        return -1

            return ans
    
