num = 53792
num1 = num

temp=0
while num1 >0:
  d=num1%10
  if num % d ==0:
    temp +=1
  num1=num1 //10
print(temp)