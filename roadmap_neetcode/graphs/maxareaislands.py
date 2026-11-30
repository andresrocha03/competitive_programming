#Problem: Given a grid of 1s and 0s, find the maximum area of connected components of 1s.
#Solution: Use dfs to traverse and mark visited nodes, while counting the area of each island.

class Solution:
    def maxAreaOfIsland(self, grid: List[List[int]]) -> int:
        m = len(grid)
        n = len(grid[0])
        visited = [[False] * n for _ in range(m)]

        drow = [-1,0,1,0]
        dcolumn = [0,1,0,-1]
    
        def dfs(i: int, j:int)->int:            
            visited[i][j] = True
            area = 1

            for x in range(4):
                row_v = i + drow[x]
                column_v = j + dcolumn[x]
                if 0 <= row_v < m and 0 <= column_v < n:
                    if not visited[row_v][column_v] and grid[row_v][column_v] == 1:
                        area += dfs(row_v, column_v)
            return area

        max_area = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 1 and not visited[i][j]:
                    curr_area = dfs(i,j)
                    max_area = max(max_area, curr_area)

        return max_area
        