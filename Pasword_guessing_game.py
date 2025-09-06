import random

easy_passwords = ["123456", "password", "12345678", "qwerty", "abc123"]
medium_passwords = ["letmein", "welcome", "iloveyou", "admin123", "password1"]
hard_passwords = ["P@ssw0rd!", "S3cureP@ss", "Tricky123!", "C0mpl3x#1", "H@rd2Guess!"]

print("Welcome to the Password Guessing Game!")
print("Choose a difficulty level:")

level = input("Type 'easy', 'medium', or 'hard' level: ").strip().lower()
if level == 'easy':
    password = random.choice(easy_passwords)
elif level == 'medium':
    password = random.choice(medium_passwords)
elif level == 'hard':
    password = random.choice(hard_passwords)
else:
    print("Invalid level selected. Defaulting to 'easy'.")
    password = random.choice(easy_passwords)

attempts = 0
max_attempts = 5
while attempts < max_attempts:
    guess = input(f"Attempt {attempts + 1}/{max_attempts}: Guess the password: ").strip()
    attempts += 1

    if guess == password:
        print(f'Congratulations! You guessed the password correctly in {attempts} attempts!')
        break
    else:
        print("Incorrect guess. Try again.")