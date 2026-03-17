# caesar_cipher.py
# Ozcan Celik — github.com/ozcanceliksf
# Caesar cipher tool — encrypt, decrypt, ROT13, brute force.

def caesar(text, shift):
    result = []
    shift = shift % 26
    for char in text:
        if char.isalpha():
            base = ord('A') if char.isupper() else ord('a')
            result.append(chr((ord(char) - base + shift) % 26 + base))
        else:
            result.append(char)
    return "".join(result)

def brute_force(ciphertext):
    print("\nAll possible shifts:")
    print("-" * 40)
    for shift in range(1, 26):
        print(f"  Shift {shift:>2}: {caesar(ciphertext, -shift)}")

if __name__ == "__main__":
    print("=== CAESAR CIPHER ===")
    print("1. Encrypt  2. Decrypt  3. ROT13  4. Brute Force")
    choice = input("Choose: ").strip()
    text = input("Text: ")

    if choice == "1":
        shift = int(input("Shift: "))
        print(f"\nEncrypted: {caesar(text, shift)}")
    elif choice == "2":
        shift = int(input("Shift: "))
        print(f"\nDecrypted: {caesar(text, -shift)}")
    elif choice == "3":
        print(f"\nROT13: {caesar(text, 13)}")
    elif choice == "4":
        brute_force(text)
