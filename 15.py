def ten_to_bin(x):
  """Translates the natural number x from a decimal system to a binary system"""
  if x == 0:
    return '0'
  bin =''
  while x > 0:
    bin = str(x % 2) + bin
    x = x // 2
  return bin
  
  
print(ten_to_bin(int(input())))
