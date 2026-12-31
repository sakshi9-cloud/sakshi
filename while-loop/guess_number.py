# number guessing game using while loop
secret = 7
guess = 0
while guess != secret:
    guess = int(input("guess a number (1-10): "))
    if guess < secret:
        print("too low")
    elif guess > secret:
        print("too high")
print("correct guess!")