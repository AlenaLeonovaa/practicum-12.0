def combin(n, k):
  """C(n, k) = C(n-1, k-1) + C(n-1, k)"""
  if k < 0 or k > n:
    return 0
  if k == 0 or k == n:
    return 1
  return combin(n - 1, k - 1) + combin(n - 1, k)
  
  
n, k = map(int, input().split())
print(combin(n, k))
