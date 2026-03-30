# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
from collections import deque

class Solution:
    def levelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        queue = deque()
        return self.bfs(root, queue)

    def bfs(self, root, queue) -> List[List[int]]:
        output = []

        if not root:
            return output

        queue.append(root)

        while len(queue) > 0:
            level_list = []
            for _ in range(len(queue)):
                curr = queue.popleft()
                level_list.append(curr.val)
                if curr.left:
                    queue.append(curr.left)
                if curr.right:
                    queue.append(curr.right)
            output.append(level_list[:])

        return output
