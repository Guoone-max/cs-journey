def check(guess, answer):
    if guess < answer:
        return "too small"
    elif guess > answer:
        return "too big"
    else:
        return "correct"

answer = 50

while True:
    guess = int(input("Guess a number (1-100): "))
    result = check(guess, answer)
    print(result)
    if result == "correct":
        break

print("You got it!")
