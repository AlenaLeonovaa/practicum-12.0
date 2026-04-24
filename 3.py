def progress(a1, d, n):
  """Returns the nth term of the arithmetic progression."""
  if n == 1:
    return a1
  else:
    return d + progress(a1, d, n - 1)
    
    
a1, d, n = map(int, input().split())
print(progress(a1, d, n))
