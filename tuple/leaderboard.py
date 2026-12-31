# leaderboard
data = (("riya", 88), ("aman", 94), ("kabir", 91))
lst = list(data)
# sort by marks using simple loop
for i in range(len(lst)):
    for j in range(i + 1, len(lst)):
        if lst[j][1] > lst[i][1]:
            temp = lst[i]
            lst[i] = lst[j]
            lst[j] = temp
print(lst)