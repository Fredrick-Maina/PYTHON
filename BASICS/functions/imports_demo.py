# imports_demo.py - Importing Libraries
# This script demonstrates several modules from Python's standard library.

import os
import datetime
import string
import hashlib

print("=" * 40)
print("LIBRARY DEMOS")
print("=" * 40)

# ===========================
# Module 1: os
# ===========================

print("\n--- os module ---")
print(f"Current directory: {os.getcwd()}")
print(f"Files here: {os.listdir('.')[:5]}")   # first 5 files

# ===========================
# Module 2: datetime
# ===========================

print("\n--- datetime module ---")
now = datetime.datetime.now()
print(f"Current date and time: {now}")
print(f"Formatted: {now.strftime('%Y-%m-%d %H:%M:%S')}")

# ===========================
# Module 3: string
# ===========================

print("\n--- string module ---")
print(f"Uppercase letters: {string.ascii_uppercase}")
print(f"Digits:            {string.digits}")
print(f"Punctuation:       {string.punctuation}")

# Check a password for character variety
password = "S3cure!Pass"
has_upper = any(c in string.ascii_uppercase for c in password)
has_digit = any(c in string.digits for c in password)
has_special = any(c in string.punctuation for c in password)

print(f"\nPassword '{password}' analysis:")
print(f"  Has uppercase: {has_upper}")
print(f"  Has digit:     {has_digit}")
print(f"  Has special:   {has_special}")

# ===========================
# Module 4: hashlib
# ===========================

print("\n--- hashlib module ---")
default_input = "password"
hash_object = hashlib.sha256(default_input.encode())
hex_digest = hash_object.hexdigest()

print(f"Input string: '{default_input}'")
print(f"SHA-256 hash: {hex_digest}")
print(f"\nTry changing default_input to a different string and rerun!")
