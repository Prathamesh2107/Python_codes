arr = [1,2,2,1,1,3]

count={}

for i in arr:
  if i not in count:
    count[i]=1
  else:
    count[i]=count[i]+ 1

temp=list(count.values())
print(temp)

for i in temp:
  if temp.count(i) > 1:
    print("False")
    break
else:
  print("True")