# find the largest of two numbers
a = int(input("enter first number: "))
b = int(input("enter second number: "))
if a > b:
    print("largest =", a)
elif b > a:
    print("largest =", b)
else:
    print("both are equal")