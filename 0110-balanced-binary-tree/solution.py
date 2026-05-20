# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def __init__(self):
        self.ans=True

    def maxDepth(self, root: Optional[TreeNode]) -> int:
        #base case
        if root is None:
            return 0
        #recursive case
        leftdepth=self.maxDepth(root.left)
        rightdepth=self.maxDepth(root.right)

        if abs(leftdepth-rightdepth)>1:
            self.ans=False

        return max(leftdepth,rightdepth)+1

    def isBalanced(self, root: Optional[TreeNode]) -> bool:
        self.maxDepth(root)
        return self.ans
