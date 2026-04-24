def sum_progress(a1, d, n):
  """Returns the sum of n terms of the arithmetic progression."""
  if n == 1:
    return a1
  else:
    return sum_progress(a1, d, n - 1) + (a1 + d * (n - 1))


a1, d, n = map(int, input().split())
print(sum_progress(a1, d, n))