def count(a, b):
  """Counts the number of squares that 
  can be cut off from the rectangle a x b,
  each time cutting off the largest"""
  if a == b:
    return 1
  if a > b:
    return 1 + count(a - b, b)
  return 1 + count(a, b - a)


print(count(int(input()), int(input())))
