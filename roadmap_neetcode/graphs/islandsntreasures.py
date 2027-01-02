# first idea
# From each land cell
    # I run dijkstra O((V+E)logE)
    # I will find out the distance from one cell to all others
    # then I can iterate through dists array and find out distance to nearest treasure O(V)
    # i modify grid in place
# I need to run this from all nodes O(V(V+E)logE)
# Each node has at most 4 neighbors -> E = O(V)
# O(V²logV)

# second idea
    # multisource bfs

from collections import deque

class Solution:
    def islandsAndTreasure(self, grid: List[List[int]]) -> None:
        m, n = len(grid), len(grid[0])
        INF = 2147483647
        q = deque()

        # Insert all treasure chests into the queue
        for i in range(m):
            for j in range(n):
                if grid[i][j] == 0:
                    q.append((i, j))

        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

        while q:
            i, j = q.popleft()

            for di, dj in directions:
                ni, nj = i + di, j + dj

                if 0 <= ni < m and 0 <= nj < n:
                    if grid[ni][nj] == INF:
                        grid[ni][nj] = grid[i][j] + 1
                        q.append((ni, nj))


    