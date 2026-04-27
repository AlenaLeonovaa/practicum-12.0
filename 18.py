def simmetr(s, i, j):
  """Determines whether the part of the s string from i to j is symmetrical"""
  if i >= j:
    return True
  if s[i] != s[j]:
    return False
  return simmetr(s, i + 1, j - 1)


s = input()
i, j = map(int, input().split())
print(simmetr(s, i, j))
