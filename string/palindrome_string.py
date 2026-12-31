# check if a string is a palindrome
text = input("enter a string: ")
clean = text.lower()
if clean == clean[::-1]:
    print("palindrome string")
else:
    print("not a palindrome string")