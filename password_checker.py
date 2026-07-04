import re

password = input("Enter Password: ")

score = 0

if len(password) >= 8:
    score += 1

if re.search(r"[A-Z]", password):
    score += 1

if re.search(r"[a-z]", password):
    score += 1

if re.search(r"\d", password):
    score += 1

if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
    score += 1

print("\nPassword Analysis")

if score <= 2:
    print("Strength : Weak")
elif score == 3 or score == 4:
    print("Strength : Medium")
else:
    print("Strength : Strong")

if len(password) < 8:
    print("- Password should be at least 8 characters.")

if not re.search(r"[A-Z]", password):
    print("- Add an uppercase letter.")

if not re.search(r"[a-z]", password):
    print("- Add a lowercase letter.")

if not re.search(r"\d", password):
    print("- Add a number.")

if not re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
    print("- Add a special character.")