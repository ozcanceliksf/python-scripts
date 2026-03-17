# base64_tool.py
# Ozcan Celik — github.com/ozcanceliksf
# Base64 encoder and decoder.

import base64

def encode(text):
    return base64.b64encode(text.encode()).decode()

def decode(encoded):
    try:
        return base64.b64decode(encoded.encode()).decode()
    except Exception as e:
        return f"[ERROR] {e}"

if __name__ == "__main__":
    print("1. Encode   2. Decode")
    choice = input("Choose: ").strip()
    if choice == "1":
        text = input("Text: ")
        print(f"\nEncoded: {encode(text)}")
    elif choice == "2":
        encoded = input("Base64: ").strip()
        print(f"\nDecoded: {decode(encoded)}")
