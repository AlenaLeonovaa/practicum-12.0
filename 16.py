def digit_to_char(digit):
  """Converts a digit (0-15) to a symbol (0-9, A-F) for number systems up to 16"""
  return "0123456789ABCDEF"[digit]
  

def ten_to_n(x, n):
  """Translates the natural number x from the decimal system to the n-rigid system"""
  if x < n:
    return digit_to_char(x)
  return ten_to_n(x // n, n) + digit_to_char(x % n)


print(ten_to_n(int(input()), int(input())))
