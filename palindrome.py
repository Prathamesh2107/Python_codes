x=121
temp=0
if x<0:
    print(False) 

while x>0:
    d=x % 10
    temp=temp * 10 + d
    x=x//10
if x==temp:
    print(True)
else:
    print(False)
print(temp)