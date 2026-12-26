#Problem: Given n nodes and a list of edges with weights, find the minimum time it takes for a signal sent from node k to reach all nodes.
#Solution: Use Dijkstra's algorithm to find the shortest path from node k to all other nodes. Return the maximum distance found, or -1 if any node is unreachable.
class Solution:
    def networkDelayTime(self, times: List[List[int]], n: int, k: int) -> int:
        #build adj_list
        adj_list = {i:[] for i in range(n+1)}
        for edge in times:
            adj_list[edge[0]].append([edge[2], edge[1]])

        #dijkstra
        dist = [float("inf")]*(n+1)
        dist[k] = 0
        to_visit = [[0,k]]
        heapq.heapify(to_visit)

        while(len(to_visit) != 0):
            v = heapq.heappop(to_visit)

            if (dist[v[1]] < v[0]):
                continue
            
            for w,u in adj_list[v[1]]:
                if dist[v[1]]+w < dist[u]:
                    dist[u] = dist[v[1]] + w
                    heapq.heappush(to_visit, [dist[u],u])
        answer = max(dist[1:])
        return answer if answer != float('inf') else -1