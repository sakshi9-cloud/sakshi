# sum of first n natural numbers
n = int(input("enter n: "))
s = 0
for i in range(1, n + 1):
    s = s + i
print("sum =", s)