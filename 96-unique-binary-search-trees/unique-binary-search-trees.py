class Solution:

  def numTrees(self, n: int) -> int:
    catalan = 1
    for i in range(n):
      catalan = catalan * 2 * (2 * i + 1) // (i + 2)
    return catalan