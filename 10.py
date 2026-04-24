def maxlist(a):
  """finds the maximum element in the list of integers"""
  if len(a) == 1:
    return a[0]
  if a[0] > maxlist(a[1:]):
    return a[0]
  return maxlist(a[1:])


print(maxlist(list(map(int, input().split()))))
