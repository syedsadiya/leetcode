from collections import Counter


class Solution:

  def exist(self, board: list[list[str]], word: str) -> bool:
    m = len(board)
    n = len(board[0])

    if len(word) > m * n:
      return False

    board_counts = Counter(ch for row in board for ch in row)
    word_counts = Counter(word)
    for ch, cnt in word_counts.items():
      if board_counts[ch] < cnt:
        return False

    # Start from the less frequent end to prune dead branches earlier
    if board_counts[word[-1]] < board_counts[word[0]]:
      word = word[::-1]

    directions = ((1, 0), (-1, 0), (0, 1), (0, -1))

    def dfs(r: int, c: int, idx: int) -> bool:
      if idx == len(word) - 1:
        return True

      orig = board[r][c]
      board[r][c] = "#"

      for dr, dc in directions:
        nr, nc = r + dr, c + dc
        if (
            0 <= nr < m
            and 0 <= nc < n
            and board[nr][nc] == word[idx + 1]
            and dfs(nr, nc, idx + 1)
        ):
          board[r][c] = orig
          return True

      board[r][c] = orig
      return False

    for r in range(m):
      for c in range(n):
        if board[r][c] == word[0] and dfs(r, c, 0):
          return True

    return False