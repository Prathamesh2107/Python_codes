s = "anagram"
t = "nagaram"

if len(s)!=len(t):
  print("False")

  
    
else:
  for i in s:
    if s.count(i) != t.count(i):
      print("False")
      break
  else:
    print("True")