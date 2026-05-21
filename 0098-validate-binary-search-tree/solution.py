# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:
    def help(self,root,mx,mn):
        if root is None:
            return True
        if root.val<mn or root.val>mx:
            return False

        checkleft=self.help(root.left,root.val-1,mn)
        checkright=self.help(root.right,mx,root.val+1)
        if checkleft is True and checkright is True:
            return True 
        else:
            return False

    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        return self.help(root,10000000000,-10000000000)
