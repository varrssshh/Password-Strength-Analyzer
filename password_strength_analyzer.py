import re
import random

print("\n========== PASSWORD STRENGTH ANALYZER ==========\n")

password = input("Enter Password: ")

score = 0

# Common passwords list (Uniqueness Check)
common_passwords = [
    "password",
    "123456",
    "password123",
    "qwerty",
    "admin",
    "welcome",
    "abc123",
    "letmein",
    "iloveyou"
]

print("\n========== PASSWORD ANALYSIS ==========\n")

# Length Check
if len(password) >= 8:
    print("✓ Good Length")
    score += 1
else:
    print("✗ Password should contain at least 8 characters")

# Uppercase Check
if re.search(r"[A-Z]", password):
    print("✓ Contains Uppercase Letter")
    score += 1
else:
    print("✗ Missing Uppercase Letter")

# Lowercase Check
if re.search(r"[a-z]", password):
    print("✓ Contains Lowercase Letter")
    score += 1
else:
    print("✗ Missing Lowercase Letter")

# Number Check
if re.search(r"[0-9]", password):
    print("✓ Contains Number")
    score += 1
else:
    print("✗ Missing Number")

# Special Character Check
if re.search(r"[!@#$%^&*()_+=<>?/{}~]", password):
    print("✓ Contains Special Character")
    score += 1
else:
    print("✗ Missing Special Character")

# Uniqueness Check
if password.lower() in common_passwords:
    print("✗ Common Password Detected")
else:
    print("✓ Password Appears Unique")
    score += 1

# Password Strength
print("\n========== RESULT ==========\n")

if score <= 2:
    strength = "WEAK"
elif score <= 4:
    strength = "MEDIUM"
else:
    strength = "STRONG"

print("Password Strength:", strength)

# Suggestions
print("\n========== SUGGESTIONS ==========\n")

if len(password) < 8:
    print("- Increase password length")

if not re.search(r"[A-Z]", password):
    print("- Add uppercase letters")

if not re.search(r"[a-z]", password):
    print("- Add lowercase letters")

if not re.search(r"[0-9]", password):
    print("- Add numbers")

if not re.search(r"[!@#$%^&*()_+=<>?/{}~]", password):
    print("- Add special characters")

if password.lower() in common_passwords:
    print("- Avoid common passwords")

# Strong Password Suggestion
if strength != "STRONG":

    upper = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
    lower = "abcdefghijklmnopqrstuvwxyz"
    digits = "0123456789"
    special = "@#$%&!"

    suggested_password = (
        random.choice(upper)
        + random.choice(lower)
        + random.choice(digits)
        + random.choice(special)
        + ''.join(random.choices(lower + digits, k=6))
    )

    print("\nSuggested Strong Password:")
    print(suggested_password)

print("\nThank You For Using Password Strength Analyzer")
