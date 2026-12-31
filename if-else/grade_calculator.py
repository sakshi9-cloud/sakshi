# calculate grade from marks
marks = int(input("enter marks (0-100): "))
if marks >= 90:
    print("grade A")
elif marks >= 75:
    print("grade B")
elif marks >= 60:
    print("grade C")
elif marks >= 40:
    print("grade D")
else:
    print("fail")