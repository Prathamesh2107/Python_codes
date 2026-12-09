left = 1
right = 22
temp=[]
for i in range(left,right+1):
  n=i
  while n>0:
    d=n%10
  
    if d!=0 and i%d==0:
      n=n//10
    else:
      break
  if n==0:
    temp.append(i)
print(temp)