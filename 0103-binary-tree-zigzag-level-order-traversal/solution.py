# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
import queue
class Solution:
    def zigzagLevelOrder(self, root: Optional[TreeNode]) -> List[List[int]]:
        ans=[]
        if root is None:
            return ans
        q=queue.Queue()
        q.put(root)
        ans.append([root.val])

        while q.qsize()>0:
            level=[]
            l=q.qsize()
            for i in range(l):
                front=q.get()
                if front.left!=None:
                    q.put(front.left)
                    level.append(front.left.val)
                if front.right!=None:
                    q.put(front.right)
                    level.append(front.right.val)
            if len(level)>0:
                if len(ans)%2==1:
                    level.reverse()
                ans.append(level)
        return ans 
