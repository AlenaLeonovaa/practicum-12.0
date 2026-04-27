def numbers(x):
  """Recursively outputs the digits of the natural number x in reverse order."""
  if x < 10:
    print(x)
    return
  print(x % 10)
  numbers(x // 10)


print(numbers(int(input())))
