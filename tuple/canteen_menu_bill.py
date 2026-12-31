# canteen menu bill
menu = (("samosa", 15), ("tea", 10), ("poha", 25))
total = 0
for item, rate in menu:
    q = int(input(item + " qty: "))
    total = total + rate * q
print("total:", total)
