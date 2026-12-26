# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, x):
#         self.val = x
#         self.left = None
#         self.right = None


# Ideas:
# If I start DFS from the root, 3 possibilities:
    # check if root is p or q. if so, we return curr node.
    # check the left subtree
    # check the right subtree
    # if right and left return something, curr node is lca
    # return curr node if left and right return something
    # 
    # O(V+E) time complexity, since its a tree we know E = V -1 and O(V)
    # O(h) space complexity where h is recursive stack size
class Solution:
    def lowestCommonAncestor(self, root: 'TreeNode', p: 'TreeNode', q: 'TreeNode') -> 'TreeNode':
        
        def dfs(node: TreeNode)-> TreeNode|None:
            if node is None:
                return None

            if node == p or node == q: 
                return node

            left = dfs(node.left)
            right = dfs(node.right)

            if (left is not None and right is not None):
                return node
            elif left:
                return left
            elif right: 
                return right

            return None

        return dfs(root)







