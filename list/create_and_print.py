# create a list of numbers and print it
n = int(input("how many elements: "))
items = []
for i in range(n):
    val = int(input("enter number: "))
    items.append(val)
print("list:", items)