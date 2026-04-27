def odd_list(a, n):
  """Recursively returns the list of even items from list a"""
  if n == 0:
    return []
  if a[0] % 2 == 0:
    return [a[0]] + odd_list(a[1:], n-1)
  return odd_list(a[1:], n-1)
  
  
print(odd_list(list(map(int, input().split())), int(input())))
