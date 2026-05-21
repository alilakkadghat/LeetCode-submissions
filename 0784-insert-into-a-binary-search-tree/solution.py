# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def insertIntoBST(self, root: Optional[TreeNode], target: int) -> Optional[TreeNode]:
        newNode=TreeNode(target)
        if root is None:
            return newNode
 
        if root.val > target:
              root.left = self.insertIntoBST(root.left, target)
        else: 
            root.right = self.insertIntoBST(root.right, target)
        return root

