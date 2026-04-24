def nod(a, b):
  """outputs the largest common divisor of a and b"""
  if b == 0:
    return a
  return nod(b, a % b)
  
  
a, b = map(int, input().split())  
print(nod(a, b))
  