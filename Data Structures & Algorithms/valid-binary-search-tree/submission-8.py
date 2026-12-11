# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right

"""
1. Compare left element to current
2. Compare right element to current
3. Proceed if no rules were broken

            10
        5       12
    2       6


Moving left: Upper limit changes to current node
Moving right: Lower limit changes to current node
Limits must carry beyond levels

"""


class Solution:
    def isValidBST(self, root: Optional[TreeNode]) -> bool:
        if not root:
            return True
        
        def validate(root, lo, hi):
            if not root:
                return True
            if not lo < root.val < hi:
                return False
            return validate(root.left, lo, root.val) and validate(root.right, root.val, hi)

        return validate(root, float('-inf'), float('inf'))
