def mod_number(a, b):
  """Returns the remainder of division a by b"""
  if a < b:
    return a
  else:
    return mod_number(a - b, b)


a, b = map(int, input().split())
print(mod_number(a, b))
