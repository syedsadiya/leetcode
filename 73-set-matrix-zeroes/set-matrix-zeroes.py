class Solution:

  def setZeroes(self, matrix: list[list[int]]) -> None:
    """Do not return anything, modify matrix in-place instead."""
    m = len(matrix)
    n = len(matrix[0])

    first_row_zero = any(matrix[0][c] == 0 for c in range(n))

    # Use matrix[r][0] and matrix[0][c] as markers for rows 1..m-1 and cols 0..n-1
    for r in range(1, m):
      for c in range(n):
        if matrix[r][c] == 0:
          matrix[r][0] = 0
          matrix[0][c] = 0

    # Zero out inner cells based on row/column markers
    for r in range(1, m):
      for c in range(1, n):
        if matrix[r][0] == 0 or matrix[0][c] == 0:
          matrix[r][c] = 0

    # Zero out column 0 if needed (marked by matrix[0][0] == 0)
    if matrix[0][0] == 0:
      for r in range(m):
        matrix[r][0] = 0

    # Zero out row 0 if it originally contained a zero
    if first_row_zero:
      for c in range(n):
        matrix[0][c] = 0