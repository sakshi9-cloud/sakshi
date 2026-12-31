# month finder
months = ("jan", "feb", "mar", "apr", "may", "jun", "jul", "aug", "sep", "oct", "nov", "dec")
m = int(input("month no: "))
if m >= 1 and m <= 12:
    print(months[m - 1])