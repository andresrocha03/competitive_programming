# use some graph traversal technique
# lets think about dijkstra's algorithm 
# i think we could adapt it to our problem
# we should multiply the edges weights within a path to compute its probability
# we need maximum probability
# we start with a bfs
# we a max-heap to decide the next node to process
# we replace dijkstra's classic relax mechanism of summing weights by multiplying weights.
# O((V+E)logV) - time complexity
# O(V+E) - space complexity

class Solution:
    def maxProbability(self, n: int, edges: list[list[int]], succProb: list[float], start_node: int, end_node: int) -> float:
        # construct adjacency list
        adj_list = {i:[] for i in range(n)}
        for i,e in enumerate(edges):
            u = e[0]
            v = e[1]
            adj_list[u].append((succProb[i], v))
            adj_list[v].append((succProb[i], u))

        
        #adapting dijkstra
        pq = []
        probs = [0]*n
        probs[start_node] = 1
        heapq.heappush(pq, (-1,start_node))

        while (len(pq)>0):
            v = heapq.heappop(pq)

            if -v[0] < probs[v[1]]:
                continue

            for u in adj_list[v[1]]:
                new_prob = (-v[0])*u[0] # prob of reaching v from source times prob of reaching u from v
                if (new_prob) > probs[u[1]]:
                    probs[u[1]] = new_prob 
                    heapq.heappush(pq, (-new_prob, u[1]))
        
    

        return probs[end_node]
    