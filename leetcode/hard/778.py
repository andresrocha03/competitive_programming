# Observations 
# If I am in day t, in square whose elevation is e and I awnt to move to a square whose elevation is f:
    # I need to wait f-t days to reach f if f > t.
# Lets interpret the grid into a graph:
    # for each square u, we compute the cost of traveling to a neighbor v as max(u,v).
    # each square is a node with weighted edges to its 4-directionally adjacent squares.

# Now, we wnat to find out minimum time to reach bottom right square. We can use Dijkstra to compute shortest path!
# Dijkstra is O((V+E)LOG(V))

import heapq

class Solution:
    def swimInWater(self, grid: list[list[int]]) -> int:
        n = len(grid)

        dx = [0, 0, 1, -1]
        dy = [1, -1, 0, 0]

        # Dijkstra initialization
        pq = [(grid[0][0], 0, 0)]
        dist = [[float('inf')] * n for _ in range(n)]
        dist[0][0] = grid[0][0]

        while pq:
            t, i, j = heapq.heappop(pq)

            # Ignore outdated heap entries
            if t > dist[i][j]:
                continue

            # Destination reached
            if i == n - 1 and j == n - 1:
                return t

            for x, y in zip(dx, dy):
                nx = i + x
                ny = j + y

                # Check grid boundaries
                if not (0 <= nx < n and 0 <= ny < n):
                    continue

                # Compute edge cost
                cost = max(grid[i][j], grid[nx][ny])

                # Relax edge
                new_dist = max(dist[i][j], cost)

                if new_dist < dist[nx][ny]:
                    dist[nx][ny] = new_dist
                    heapq.heappush(pq, (new_dist, nx, ny))

        return dist[n - 1][n - 1]


