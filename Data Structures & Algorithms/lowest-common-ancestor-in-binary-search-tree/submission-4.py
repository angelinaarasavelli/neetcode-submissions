# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

class Solution:
    def lowestCommonAncestor(self, root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:

      # 3 cases: 

      cur = root

      while cur: 
        # case 1 p and q are greater than root 
        if p.val > cur.val and q.val > cur.val: 
            cur = cur.right
        
        # case 2 p and q are less than root
        elif p.val < cur.val and q.val < cur.val: 
            cur = cur.left
        
        # case 2 there is a split between the two nodes and they fall
        # on either side of the root node
        else:
            return cur