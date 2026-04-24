numbers = list(map(int,input().split()))
shift = input()

direction = shift[0]
steps = int(shift[1:])

steps %= len(numbers)

if direction == "R":
  result = numbers[-steps:] + numbers[:-steps]
if direction == "l":
  result = numbers[steps:] + numbers[:steps]
  
print(result)
