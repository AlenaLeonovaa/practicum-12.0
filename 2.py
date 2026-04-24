def count(n):
  """Returns the number of digits in n"""
  if n < 10:
    return 1
  else:
    return 1 + count(n // 10)

print(count(int(input())))