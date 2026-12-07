nums = [-1,-2,-3,-4,3,2,1]
temp=1
for i in nums:
  temp = temp * i


if temp > 0:
  print("1")
elif temp < 0:
  print("-1")
else:
  print("0")