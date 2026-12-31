# check if a single letter is a vowel or consonant
ch = input("enter a single letter: ").lower()
if ch in ("a", "e", "i", "o", "u"):
    print("vowel")
else:
    print("consonant")