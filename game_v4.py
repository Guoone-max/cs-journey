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
    try:
        guess = int(input("Guess a number (1-100): "))
    except ValueError:
        print("Please enter a number!")
        continue
    result = check(guess, answer)
    print(result)
    if result == "correct":
        break
