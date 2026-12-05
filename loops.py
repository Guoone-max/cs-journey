def check(guess, answer):
    if guess < answer:
        return "too small"
    elif guess > answer:
        return "too big"
    else:
        return "correct"

answer = 50
guess = 45

while check(guess, answer) != "correct":
    print(guess, check(guess, answer))
    guess = guess + 1

print("finally got it:", guess)
