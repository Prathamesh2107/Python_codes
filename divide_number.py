num = 3272

temp=0
while num >0:
  d=num%10
  if num % d ==0:
    temp +=1
  num=num//10
print(temp)