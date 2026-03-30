# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def inorderTraversal(self, root: Optional[TreeNode]) -> List[int]:
        output = []

        return self.inorder(root, output)
    
    def inorder(self, root, inorder_list):
        if not root:
            return inorder_list
        self.inorder(root.left, inorder_list)
        inorder_list.append(root.val)
        self.inorder(root.right, inorder_list)
        return inorder_list
