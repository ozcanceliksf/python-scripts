# port_scanner.py
# Ozcan Celik — github.com/ozcanceliksf
# TCP port scanner using Python sockets.

import socket
import sys
from datetime import datetime

def scan_port(host, port, timeout=0.5):
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        result = sock.connect_ex((host, port))
        sock.close()
        return result == 0
    except socket.error:
        return False

def resolve_host(host):
    try:
        return socket.gethostbyname(host)
    except socket.gaierror:
        print(f"[ERROR] Could not resolve: {host}")
        sys.exit(1)

def scan_range(host, start_port, end_port):
    ip = resolve_host(host)
    open_ports = []

    print("=" * 50)
    print(f"  Target  : {host} ({ip})")
    print(f"  Range   : {start_port} - {end_port}")
    print(f"  Started : {datetime.now().strftime('%H:%M:%S')}")
    print("=" * 50)

    for port in range(start_port, end_port + 1):
        if scan_port(ip, port):
            open_ports.append(port)
            print(f"  [OPEN]  Port {port}")

    print("=" * 50)
    print(f"  Done. {len(open_ports)} open port(s) found.")
    print("=" * 50)
    return open_ports

if __name__ == "__main__":
    target = input("Target host: ").strip()
    start = int(input("Start port: "))
    end = int(input("End port: "))
    scan_range(target, start, end)
