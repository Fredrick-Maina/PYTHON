# files_demo.py - Reading and Writing Files
# This script loads a wordlist and demonstrates file I/O.

# ===========================
# Part 1: Reading a file with a context manager
# ===========================

print("=" * 40)
print("LOADING WORDLIST")
print("=" * 40)

common_passwords = []

with open("common_passwords.txt", "r") as f:
    for line in f:
        common_passwords.append(line.strip().lower())

print(f"Loaded {len(common_passwords)} common passwords.")
print(f"First three: {common_passwords[:3]}")
print(f"Last three:  {common_passwords[-3:]}")

# ===========================
# Part 2: Checking a password against the list
# ===========================

print("\n" + "=" * 40)
print("PASSWORD CHECK")
print("=" * 40)

test_passwords = ["admin", "S3cure!Pass", "qwerty", "MyR4nd0mPw!"]

for pw in test_passwords:
    if pw.lower() in common_passwords:
        print(f"  '{pw}' -> FOUND in common list (weak!)")
    else:
        print(f"  '{pw}' -> Not in common list (good)")

# ===========================
# Part 3: Writing results to a file
# ===========================

print("\n" + "=" * 40)
print("WRITING RESULTS")
print("=" * 40)

with open("check_results.txt", "w") as f:
    f.write("Password Check Results\n")
    f.write("=" * 30 + "\n")
    for pw in test_passwords:
        status = "WEAK" if pw.lower() in common_passwords else "OK"
        f.write(f"{pw} -> {status}\n")

print("Results written to check_results.txt")

# ===========================
# Part 4: Reading the file we just wrote
# ===========================

print("\nContents of check_results.txt:")
with open("check_results.txt", "r") as f:
    print(f.read())
