# functions_demo.py - Defining and Calling Functions
# Run this script and study how each function works.
# Then try creating your own function at the bottom.

# ===========================
# Function 1: greet()
# ===========================

def greet(name):
    """Print a welcome message for the given name."""
    print(f"Hello, {name}. Welcome to the system.")


# ===========================
# Function 2: check_length()
# ===========================

def check_length(password, min_length=8):
    """Return True if the password meets the minimum length."""
    return len(password) >= min_length


# ===========================
# Function 3: score_password()
# ===========================

def score_password(password, common_list):
    """Return a numeric strength score (0-5) for the given password."""
    score = 0

    if len(password) >= 8:
        score += 1
    if len(password) >= 12:
        score += 1
    if any(c.isdigit() for c in password):
        score += 1
    if any(c.isupper() for c in password):
        score += 1
    if password not in common_list:
        score += 1

    return score


# ===========================
# Calling the functions
# ===========================

print("=" * 40)
print("FUNCTION DEMOS")
print("=" * 40)

# greet()
print("\n--- greet() ---")
greet("Alice")
greet("Bob")

# check_length()
print("\n--- check_length() ---")
print(f"check_length('short'):          {check_length('short')}")
print(f"check_length('short', 4):       {check_length('short', 4)}")
print(f"check_length('longenough'):      {check_length('longenough')}")

# score_password()
print("\n--- score_password() ---")
common = ["123456", "password", "qwerty", "letmein", "admin"]

test_passwords = ["hi", "password", "Tr0ub4dor", "TryHackMe2025!"]

for pw in test_passwords:
    s = score_password(pw, common)
    print(f"  score_password('{pw}') = {s}")

# ===========================
# Try it yourself!
# ===========================
# Create a function called is_long_enough(password) that returns
# True if the password is 12 or more characters. Call it below.
