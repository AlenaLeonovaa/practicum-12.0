def function1(x, divisor=2):
  """recursive prime verification"""
  if x < 2:
    return 0
  if x == 2:
    return 1
  if divisor * divisor > x:
    return 1 
  if x % divisor == 0:
    return 0

  return function1(x, divisor + 1)
  
  
print(function1(int(input())))
