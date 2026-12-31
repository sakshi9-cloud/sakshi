# reverse a number
num = input("enter a number: ")
rev = ""
for ch in num:
    rev = ch + rev
print("reversed number =", rev)