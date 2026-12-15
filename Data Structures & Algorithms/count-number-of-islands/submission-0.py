from collections import deque
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        # recursive search from first landfall
        dirs = [[1, 0], [-1, 0], [0, 1], [0, -1]]
        ROWS, COLS = len(grid), len(grid[0])
        num_islands = 0

        # assume row,col are valid
        def bfs(row: int, col: int):
            q = deque()
            grid[row][col] = "0"
            q.append((row, col))

            while q:
                r, c = q.popleft()
                for dr, dc in dirs:
                    next_r, next_c = dr + r, dc + c
                    if (
                        next_r < 0 or next_c < 0
                        or next_r >= ROWS or next_c >= COLS
                        or grid[next_r][next_c] == "0"
                    ):
                        continue
                    grid[next_r][next_c] = "0"
                    q.append((next_r, next_c))
        
        for r in range(ROWS):
            for c in range(COLS):
                if grid[r][c] == "1":
                    bfs(r, c)
                    num_islands += 1
        return num_islands
                        
            
        