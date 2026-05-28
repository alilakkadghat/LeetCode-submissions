from collections import deque
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        ROWS, COLS = len(grid), len(grid[0])

        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        visited = [[False for _ in range(COLS)] for _ in range(ROWS)]


        def bfs(start_r, start_c):
            q = deque()
            q.append((start_r, start_c))
            visited[start_r][start_c] = True

            while q:
                row, col = q.popleft()

                # Explore all 4 neighbors
                for dr, dc in directions:
                    nr, nc = row + dr, col + dc

                    if (0 <= nr < ROWS and 
                        0 <= nc < COLS and 
                        grid[nr][nc] == "1" and 
                        not visited[nr][nc]):  # Checks if the boolean value at this coordinate is False
                        
                        visited[nr][nc] = True
                        q.append((nr, nc))
        islands=0
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c]=="1" and not visited[r][c]:
                    bfs(r,c)
                    islands+=1
        return islands

