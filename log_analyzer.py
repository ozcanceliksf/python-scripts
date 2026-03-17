# log_analyzer.py
# Ozcan Celik — github.com/ozcanceliksf
# Analyzes log files — failed logins, suspicious IPs, event stats.

import re
from collections import Counter

SAMPLE_LOG = """
2024-01-15 08:23:11 INFO User admin logged in from 192.168.1.10
2024-01-15 08:24:55 ERROR Failed login attempt for user root from 10.0.0.5
2024-01-15 08:24:56 ERROR Failed login attempt for user root from 10.0.0.5
2024-01-15 08:24:57 ERROR Failed login attempt for user root from 10.0.0.5
2024-01-15 08:25:01 WARN Disk space low on /dev/sda1
2024-01-15 08:31:44 ERROR Failed login attempt for user admin from 10.0.0.5
2024-01-15 08:32:00 ERROR Failed login attempt for user admin from 172.16.0.99
2024-01-15 09:05:33 ERROR Failed login attempt for user test from 10.0.0.5
2024-01-15 09:15:00 WARN High memory usage detected
2024-01-15 10:00:00 INFO User alice logged in from 192.168.1.50
""".strip()

def analyze(log_text):
    pattern = r'(\d{4}-\d{2}-\d{2} \d{2}:\d{2}:\d{2}) (\w+) (.+)'
    entries = []
    for line in log_text.strip().splitlines():
        m = re.match(pattern, line.strip())
        if m:
            entries.append({"level": m.group(2), "message": m.group(3)})

    ips = re.findall(r'\b(?:\d{1,3}\.){3}\d{1,3}\b', log_text)
    level_counts = Counter(e["level"] for e in entries)
    ip_counts    = Counter(ips)
    failed       = [e for e in entries if "Failed login" in e["message"]]

    print("=" * 55)
    print("  LOG REPORT")
    print("=" * 55)
    print(f"  Total   : {len(entries)}  |  INFO: {level_counts.get('INFO',0)}  WARN: {level_counts.get('WARN',0)}  ERROR: {level_counts.get('ERROR',0)}")
    print(f"  Failed logins: {len(failed)}")
    print("\n  Top IPs:")
    for ip, count in ip_counts.most_common(5):
        flag = " ← SUSPICIOUS" if count >= 3 else ""
        print(f"    {ip:<18} {count}x{flag}")
    print("=" * 55)

if __name__ == "__main__":
    analyze(SAMPLE_LOG)
