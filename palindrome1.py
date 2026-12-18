s = "A man, a plan: 123, prath"

new_s = ""

for i in s:
    if i.isalnum():
        new_s = new_s + i.lower()

print(new_s)