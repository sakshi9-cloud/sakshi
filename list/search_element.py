# search for an element in a list
nums = [5, 12, 19, 27, 34]
target = int(input("enter number to search: "))
if target in nums:
    print("found at index", nums.index(target))
else:
    print("not found")