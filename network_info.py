# network_info.py
# Ozcan Celik — github.com/ozcanceliksf
# Displays local network info and resolves common domains.

import socket
import platform

def get_local_ip():
    try:
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        ip = s.getsockname()[0]
        s.close()
        return ip
    except Exception:
        return "Unable to determine"

def resolve_domain(domain):
    try:
        return socket.gethostbyname(domain)
    except socket.gaierror:
        return "Could not resolve"

if __name__ == "__main__":
    print("=" * 50)
    print("  NETWORK INFO")
    print("=" * 50)
    print(f"  Hostname : {socket.gethostname()}")
    print(f"  Local IP : {get_local_ip()}")
    print(f"  OS       : {platform.system()} {platform.release()}")
    print()
    domains = ["google.com", "github.com", "tryhackme.com", "picoctf.org"]
    print("  DNS Resolution:")
    for d in domains:
        print(f"    {d:<22} -> {resolve_domain(d)}")
    print("=" * 50)
