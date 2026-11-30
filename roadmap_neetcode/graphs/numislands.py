# Problem: Given a grid of 1s and 0s, find out connected components of 1s.
# Solution: Use dfs to traverse and mark visited nodes.
class Solution:
    def numIslands(self, grid: List[List[str]]) -> int:
        m = len(grid)
        n = len(grid[0])
        visited = [[False] * n for _ in range(m)]

        drow = [-1,0,1,0]
        dcolumn = [0,1,0,-1]
        def dfs(i: int, j:int):
            if visited[i][j]:
                return
            
            visited[i][j] = True

            for x in range(4):
                row_v = i + drow[x]
                column_v = j + dcolumn[x]
                if 0 <= row_v < m and 0 <= column_v < n:
                    if grid[row_v][column_v] == '1':
                        dfs(row_v, column_v)

        number_islands = 0
        for i in range(m):
            for j in range(n):
                if grid[i][j] == '1' and not visited[i][j]:
                    dfs(i,j)
                    number_islands += 1
        
        return number_islands
        