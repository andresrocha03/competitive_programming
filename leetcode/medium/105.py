# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def buildTree(self, preorder: list[int], inorder: list[int]) -> TreeNode | None:
        inorder_map = {inorder[i]:i for i in range(len(inorder))}

        def build(pre_left:int, pre_right:int,in_left:int,in_right:int)-> TreeNode:
            if pre_left == pre_right:
                return None
           
            root = preorder[pre_left]
            root_inorder_index = inorder_map[root]
            length_left_subtree = root_inorder_index - in_left

            root_node = TreeNode(root)
            root_node.left = build(pre_left+1, pre_left+1+length_left_subtree, in_left, root_inorder_index)
            root_node.right = build(pre_left+1+length_left_subtree, pre_right, root_inorder_index+1, in_right)
            return root_node
            
        return build(0,len(preorder),0, len(inorder))