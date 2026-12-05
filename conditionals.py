def check(guess, answer):
    if guess < answer:
        return "too small"
    elif guess > answer:
        return "too big"
    else:
        return "correct"

print(check(30, 50))
print(check(70, 50))
print(check(50, 50))