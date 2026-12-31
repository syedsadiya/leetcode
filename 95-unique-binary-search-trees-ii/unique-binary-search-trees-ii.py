# Definition for a binary tree node.
# class TreeNode:
#     def __init__(self, val=0, left=None, right=None):
#         self.val = val
#         self.left = left
#         self.right = right
class Solution:

  def generateTrees(self, n: int) -> list[TreeNode | None]:
    if n <= 0:
      return []

    memo: dict[tuple[int, int], list[TreeNode | None]] = {}

    def build(start: int, end: int) -> list[TreeNode | None]:
      if start > end:
        return [None]
      if (start, end) in memo:
        return memo[(start, end)]

      trees: list[TreeNode | None] = []
      for root_val in range(start, end + 1):
        left_trees = build(start, root_val - 1)
        right_trees = build(root_val + 1, end)

        for left in left_trees:
          for right in right_trees:
            trees.append(TreeNode(root_val, left, right))

      memo[(start, end)] = trees
      return trees

    return build(1, n)