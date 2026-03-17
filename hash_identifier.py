# hash_identifier.py
# Ozcan Celik — github.com/ozcanceliksf
# Identifies hash types and generates hashes from text.

import hashlib, re

HASH_TYPES = {32: "MD5", 40: "SHA-1", 56: "SHA-224",
              64: "SHA-256", 96: "SHA-384", 128: "SHA-512"}

def identify(h):
    h = h.strip()
    is_hex = bool(re.fullmatch(r'[0-9a-fA-F]+', h))
    guess  = HASH_TYPES.get(len(h), "Unknown")
    print(f"\n  Hash   : {h[:50]}{'...' if len(h)>50 else ''}")
    print(f"  Length : {len(h)}")
    print(f"  Hex    : {'Yes' if is_hex else 'No'}")
    print(f"  Type   : {guess}")

def generate(text):
    b = text.encode()
    print(f"\n  MD5    : {hashlib.md5(b).hexdigest()}")
    print(f"  SHA-1  : {hashlib.sha1(b).hexdigest()}")
    print(f"  SHA-256: {hashlib.sha256(b).hexdigest()}")
    print(f"  SHA-512: {hashlib.sha512(b).hexdigest()}")

if __name__ == "__main__":
    print("1. Identify hash   2. Generate hashes")
    choice = input("Choose: ").strip()
    if choice == "1":
        identify(input("Hash: "))
    elif choice == "2":
        generate(input("Text: "))
