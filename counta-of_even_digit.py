nums = [12,345,2,6,7896]
temp=0
for i in nums:
      if len(str(i)) % 2==0:
          temp+=1
print(temp)