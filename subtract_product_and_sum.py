n=2372

Sum=0
Product=1
while n>0:
    temp=n%10
    Sum=Sum+temp
    Product=Product * temp
    n=n//10
print(Product - Sum)