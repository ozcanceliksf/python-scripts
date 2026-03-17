# subnet_calculator.py
# Ozcan Celik — github.com/ozcanceliksf
# Calculates subnet info from IP/CIDR notation.

def ip_to_bin(ip):
    return "".join(f"{int(p):08b}" for p in ip.split("."))

def bin_to_ip(b):
    return ".".join(str(int(b[i:i+8], 2)) for i in range(0, 32, 8))

def subnet_calc(ip, prefix):
    prefix = int(prefix)
    mask_bin = "1" * prefix + "0" * (32 - prefix)
    ip_bin   = ip_to_bin(ip)
    net_bin  = ip_bin[:prefix] + "0" * (32 - prefix)
    bcast_bin= ip_bin[:prefix] + "1" * (32 - prefix)

    print("=" * 50)
    print(f"  IP Address     : {ip}")
    print(f"  Prefix         : /{prefix}")
    print(f"  Subnet Mask    : {bin_to_ip(mask_bin)}")
    print(f"  Network        : {bin_to_ip(net_bin)}")
    print(f"  Broadcast      : {bin_to_ip(bcast_bin)}")
    print(f"  Usable Hosts   : {max(0, 2**(32-prefix) - 2)}")
    print(f"  IP (binary)    : {ip_bin}")
    print("=" * 50)

if __name__ == "__main__":
    entry = input("Enter IP/CIDR (e.g. 192.168.1.0/24): ").strip()
    ip, prefix = entry.split("/")
    subnet_calc(ip.strip(), prefix.strip())
