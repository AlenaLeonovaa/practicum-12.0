def pownum(a, n):
  """Calculates a to the power n recursively"""
  if n == 0:
    return 1
  elif n == 1:
    return a
  else:
    return a * pownum(a, n - 1)
  
  
a = float(input())
n = int(input())
print(pownum(a, n))
