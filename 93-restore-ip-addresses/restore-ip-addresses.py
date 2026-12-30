class Solution:

  def restoreIpAddresses(self, s: str) -> list[str]:
    n = len(s)
    if n < 4 or n > 12:
      return []

    result: list[str] = []

    def backtrack(start: int, parts: list[str]) -> None:
      if len(parts) == 4:
        if start == n:
          result.append(".".join(parts))
        return

      rem = n - start
      need = 4 - len(parts)
      if rem < need or rem > need * 3:
        return

      for length in (1, 2, 3):
        if start + length > n:
          break
        seg = s[start : start + length]
        if len(seg) > 1 and seg[0] == "0":
          continue
        if int(seg) > 255:
          continue

        parts.append(seg)
        backtrack(start + length, parts)
        parts.pop()

    backtrack(0, [])
    return result