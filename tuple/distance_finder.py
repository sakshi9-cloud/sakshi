# distance finder
x1 = float(input("x1: "))
y1 = float(input("y1: "))
x2 = float(input("x2: "))
y2 = float(input("y2: "))
p1 = (x1, y1)
p2 = (x2, y2)
d = ((p2[0] - p1[0])**2 + (p2[1] - p1[1])**2)**0.5
print("dist =", d)