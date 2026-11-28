import os
import platform
from pathlib import Path


GREEN = "\033[92m"
CYAN = "\033[96m"
YELLOW = "\033[93m"
RESET = "\033[0m"


def format_bytes(size):
    for unit in ("B", "KB", "MB", "GB"):
        if size < 1024:
            return "{:.2f} {}".format(size, unit)
        size /= 1024
    return "{:.2f} TB".format(size)


def show_system_monitor():
    print(CYAN + "\n╔══════════════════════════════════╗")
    print("║       RZXXY SYSTEM MONITOR       ║")
    print("╚══════════════════════════════════╝" + RESET)

    print(GREEN + "\n[ SYSTEM INFORMATION ]" + RESET)
    print("OS           :", platform.system())
    print("Platform     :", platform.platform())
    print("Architecture :", platform.machine())
    print("Python       :", platform.python_version())
    print("CPU Cores    :", os.cpu_count() or "Unavailable")
    print("Directory    :", os.getcwd())

    print(GREEN + "\n[ DISK INFORMATION ]" + RESET)

    try:
        disk = os.statvfs(".")
        total = disk.f_blocks * disk.f_frsize
        free = disk.f_bavail * disk.f_frsize
        used = total - free

        print("Total :", format_bytes(total))
        print("Used  :", format_bytes(used))
        print("Free  :", format_bytes(free))
    except OSError:
        print("Disk information unavailable.")

    print(GREEN + "\n[ MEMORY INFORMATION ]" + RESET)

    try:
        memory = {}

        with open("/proc/meminfo", "r") as file:
            for line in file:
                parts = line.split()
                if len(parts) >= 2:
                    memory[parts[0].rstrip(":")] = int(parts[1]) * 1024

        total = memory.get("MemTotal")
        available = memory.get("MemAvailable")

        if total and available is not None:
            used = total - available
            print("Total :", format_bytes(total))
            print("Used  :", format_bytes(used))
            print("Free  :", format_bytes(available))
        else:
            print("Memory information unavailable.")
    except (OSError, ValueError):
        print("Memory information unavailable.")

    input("\nPress Enter to continue...")
