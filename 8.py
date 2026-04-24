def fib(k):
  """fibonachi"""
  if k <= 1:
    return k
  return fib(k - 1) + fib(k - 2)
  
  
print(fib(int(input())))
