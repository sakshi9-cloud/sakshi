# count vowels in a string
text = input("enter a string: ").lower()
vowels = "aeiou"
count = 0
for ch in text:
    if ch in vowels:
        count = count + 1
print("vowel count =", count)