# tuple to list and back
t = (10, 20, 30)
l = list(t)
x = int(input("add: "))
l.append(x)
t = tuple(l)
print(t)
