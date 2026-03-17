# system_info.py
# Ozcan Celik — github.com/ozcanceliksf
# Displays system and environment information.

import platform, os, socket
from datetime import datetime

if __name__ == "__main__":
    print("=" * 50)
    print(f"  SYSTEM INFO — {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 50)
    print(f"  Hostname : {socket.gethostname()}")
    print(f"  OS       : {platform.system()} {platform.release()}")
    print(f"  Arch     : {platform.machine()}")
    print(f"  Python   : {platform.python_version()}")
    print()
    for key in ["USER", "HOME", "SHELL", "PATH"]:
        val = os.environ.get(key, "Not set")
        print(f"  {key:<8} : {val[:60]}{'...' if len(val)>60 else ''}")
    print("=" * 50)
