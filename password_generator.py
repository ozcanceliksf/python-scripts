# password_generator.py
# Ozcan Celik — github.com/ozcanceliksf
# Generates secure random passwords.

import random
import string

def generate_password(length=16, use_upper=True, use_lower=True,
                      use_digits=True, use_special=True):
    charset = ""
    if use_upper:   charset += string.ascii_uppercase
    if use_lower:   charset += string.ascii_lowercase
    if use_digits:  charset += string.digits
    if use_special: charset += "!@#$%^&*()_+-=[]{}|;:,.<>?"

    if not charset:
        return None

    password = []
    if use_upper:   password.append(random.choice(string.ascii_uppercase))
    if use_lower:   password.append(random.choice(string.ascii_lowercase))
    if use_digits:  password.append(random.choice(string.digits))
    if use_special: password.append(random.choice("!@#$%^&*()_+-=[]{}|;:,.<>?"))

    while len(password) < length:
        password.append(random.choice(charset))

    random.shuffle(password)
    return "".join(password)

if __name__ == "__main__":
    print("=== PASSWORD GENERATOR ===\n")
    length = int(input("Length (default 16): ") or "16")
    count  = int(input("How many? (default 1): ") or "1")
    special = input("Special chars? (y/n): ").lower() != "n"

    print()
    for i in range(1, count + 1):
        print(f"  {i:>2}. {generate_password(length, use_special=special)}")
