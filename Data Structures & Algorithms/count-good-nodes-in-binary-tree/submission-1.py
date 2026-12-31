# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:

    def goodNodes(self, root: TreeNode) -> int:
        return self.rec(root,root.val)
    


    def rec(self,n,m):
        if n==None:
            return 0
        # print("node",n.val," max",m,)
        res=1 if n.val>=m else 0
        
        res+=self.rec(n.left,max(m,n.val)) 
        res+=self.rec(n.right,max(m,n.val))

        return res
        
 



