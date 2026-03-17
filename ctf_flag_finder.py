# ctf_flag_finder.py
# Ozcan Celik — github.com/ozcanceliksf
# Searches text/files for CTF flags — plain, Base64, and hex encoded.

import re, base64, os

PATTERNS = [r'picoCTF\{[^}]+\}', r'CTF\{[^}]+\}', r'flag\{[^}]+\}']

def find_plain(text):
    found = []
    for p in PATTERNS:
        found.extend(re.findall(p, text))
    return found

def find_base64(text):
    found = []
    for c in re.findall(r'[A-Za-z0-9+/]{20,}={0,2}', text):
        try:
            decoded = base64.b64decode(c).decode("utf-8", errors="ignore")
            for p in PATTERNS:
                if re.search(p, decoded):
                    found.append(f"[BASE64] {c[:30]}... -> {decoded.strip()}")
        except:
            pass
    return found

def find_hex(text):
    found = []
    for c in re.findall(r'[0-9a-fA-F]{40,}', text):
        try:
            decoded = bytes.fromhex(c).decode("utf-8", errors="ignore")
            for p in PATTERNS:
                if re.search(p, decoded):
                    found.append(f"[HEX] -> {decoded.strip()}")
        except:
            pass
    return found

def scan(text):
    results = find_plain(text) + find_base64(text) + find_hex(text)
    if results:
        for r in results:
            print(f"  FOUND: {r}")
    else:
        print("  No flags found.")

if __name__ == "__main__":
    print("1. Scan file   2. Scan text")
    choice = input("Choose: ").strip()
    if choice == "1":
        path = input("File path: ").strip()
        if os.path.exists(path):
            with open(path, "r", errors="ignore") as f:
                scan(f.read())
        else:
            print("[ERROR] File not found.")
    elif choice == "2":
        scan(input("Paste text:\n"))
