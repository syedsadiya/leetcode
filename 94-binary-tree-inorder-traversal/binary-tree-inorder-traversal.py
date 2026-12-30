# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:

  def inorderTraversal(self, root: TreeNode | None) -> list[int]:
    result: list[int] = []
    stack: list[TreeNode] = []
    curr = root

    while curr or stack:
      while curr:
        stack.append(curr)
        curr = curr.left

      node = stack.pop()
      result.append(node.val)
      curr = node.right

    return result