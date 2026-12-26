#Problem: Given a node in a connected undirected graph, return a depp copy of the graph
#Solution: Use BFS to traverse the graph and create new nodes simultaneously. Use a map from old nodes to new nodes to keep track.

"""
# Definition for a Node.
class Node:
    def __init__(self, val: int = 0, neighbors: Optional[List['Node']] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []
"""

# check if node is None, if so we return None
# then we create a map to keep track of recently created nodes
# We BFS the graph from the given node
# for each node, process its neighbors, add them to the queue and map, and set adj_list correctly
# return the deeply copied input node


class Solution:
    def cloneGraph(self, node: Optional['Node']) -> Optional['Node']:
        
        #if node is None, we simply return None
        if node is None:
            return None

        q = deque()
        q.append(node)
        val_to_Node = {}
        val_to_Node[node.val] = Node(node.val)

        while q:
            curr = q.popleft()
            for n in curr.neighbors:
                if n.val not in val_to_Node:
                    val_to_Node[n.val] = Node(n.val)
                    q.append(n)
                val_to_Node[curr.val].neighbors.append(val_to_Node[n.val])
            
        return val_to_Node[node.val]