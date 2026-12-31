# remove duplicates while keeping order
nums = [1, 2, 2, 3, 4, 4, 5]
unique = []
for item in nums:
    if item not in unique:
        unique.append(item)
print("without duplicates:", unique)