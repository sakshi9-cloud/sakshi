# count and index
t = ("a", "b", "c", "a", "d", "a")
ch = input("enter: ")
print(t.count(ch))
if ch in t:
    print(t.index(ch))