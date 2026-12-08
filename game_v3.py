import random

def check(guess, answer):
    if guess < answer:
        return "too small"
    elif guess > answer:
        return "too big"
    else:
        return "correct"

answer = random.randint(1, 100)

for tries in range(10):
    guess = int(input("Guess a number (1-100): "))
    result = check(guess, answer)
    print(result)
    if result == "correct":
        break
