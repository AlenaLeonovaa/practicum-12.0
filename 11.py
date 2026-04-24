def count_holes(word):
  """Returns the number of letters with holes"""
  holes_letters = 'abdegopq'
  count = 0
  for char in word:
    if char in holes_letters:
      count += 1
  return count
  
text = input().split()
total_holes = 0
total_no_holes = 0

for word in text:
    total_holes += count_holes(word)
    total_no_holes += len(word) - count_holes(word)
    result = [w for w in text if count_holes(w) >= 2]

print(total_holes, total_no_holes)
print(result)
