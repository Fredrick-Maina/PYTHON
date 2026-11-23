# error_demo.py - Error Handling with try/except
# This script deliberately triggers several exceptions and catches them.

print("=" * 40)
print("ERROR HANDLING DEMOS")
print("=" * 40)

# ===========================
# Example 1: ValueError
# ===========================
print("\n--- Example 1: ValueError ---")
try:
    number = int("hello")
except ValueError:
    print("Caught ValueError: cannot convert 'hello' to int.")

# ===========================
# Example 2: FileNotFoundError
# ===========================
print("\n--- Example 2: FileNotFoundError ---")
try:
    with open("this_file_does_not_exist.txt") as f:
        data = f.read()
except FileNotFoundError:
    print("Caught FileNotFoundError: file does not exist.")

# ===========================
# Example 3: ZeroDivisionError
# ===========================
print("\n--- Example 3: ZeroDivisionError ---")
try:
    result = 10 / 0
except ZeroDivisionError:
    print("Caught ZeroDivisionError: cannot divide by zero.")

# ===========================
# Example 4: KeyError
# ===========================
print("\n--- Example 4: KeyError ---")
services = {22: "SSH", 80: "HTTP"}
try:
    print(services[9999])
except KeyError:
    print("Caught KeyError: key 9999 does not exist in the dictionary.")

# ===========================
# Example 5: IndexError
# ===========================
print("\n--- Example 5: IndexError ---")
my_list = [10, 20, 30]
try:
    print(my_list[99])
except IndexError:
    print("Caught IndexError: index 99 is out of range.")

# ===========================
# Example 6: Generic exception with message
# ===========================
print("\n--- Example 6: Generic Exception ---")
try:
    result = int("not_a_number")
except Exception as e:
    print(f"Caught Exception: {e}")

# ===========================
# Example 7: Input validation loop
# ===========================
print("\n--- Example 7: Input Validation Pattern ---")
print("(This example uses a hardcoded list to simulate user input.)")

simulated_inputs = ["abc", "xyz", "42"]
for attempt in simulated_inputs:
    try:
        value = int(attempt)
        print(f"  Valid input received: {value}")
        break
    except ValueError:
        print(f"  '{attempt}' is not a valid number. Trying next...")

print("\nAll demos complete.")
