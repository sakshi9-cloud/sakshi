# sum of digits using while loop
n = int(input("enter a number: "))
total = 0
while n > 0:
    digit = n % 10
    total = total + digit
    n = n // 10
print("sum of digits =", total)