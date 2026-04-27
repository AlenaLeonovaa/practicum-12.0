def comp(a, b, m, n):
  """Finds the maximum length of the total subsequence of rows a and b"""
  if m == 0 or n == 0:
    return 0
  if a[m - 1] == b[n - 1]:
    return 1 + comp(a, b, m - 1, n - 1)
  return max(comp(a, b, m - 1, n), comp(a, b, m, n - 1))


a = input()
b = input()
print(comp(a, b, len(a), len(b)))
