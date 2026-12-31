# sum of digits of a number
num = input("enter a number: ")
total = 0
for ch in num:
    total = total + int(ch)
print("sum of digits =", total)