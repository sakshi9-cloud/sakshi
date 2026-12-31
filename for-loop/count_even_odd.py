# count even and odd numbers from 1 to n
n = int(input("enter n: "))
even = 0
odd = 0
for i in range(1, n + 1):
    if i % 2 == 0:
        even = even + 1
    else:
        odd = odd + 1
print("even =", even)
print("odd =", odd)