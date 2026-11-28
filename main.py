import os
import sys
import platform
from modules.dns_inspector import inspect_domain
from modules.report_generator import generate_report
from modules.file_integrity import calculate_sha256, compare_sha256
from modules.http_checker import check_website
from datetime import datetime
from modules.animation import show_banner, loading_animation, scanning_animation, typing_effect
from modules.system_monitor import show_system_monitor

GREEN = "\033[92m"
CYAN = "\033[96m"
YELLOW = "\033[93m"
RED = "\033[91m"
RESET = "\033[0m"

def clear():
    os.system("clear")

def banner():
    print(GREEN + r"""
╔══════════════════════════════════════╗
║                                      ║
║   ██████╗ ███████╗██╗  ██╗██╗  ██╗  ║
║   ██╔══██╗╚══███╔╝╚██╗██╔╝╚██╗██╔╝  ║
║   ██████╔╝  ███╔╝  ╚███╔╝  ╚███╔╝   ║
║   ██╔══██╗ ███╔╝   ██╔██╗  ██╔██╗   ║
║   ██║  ██║███████╗██╔╝ ██╗██╔╝ ██╗  ║
║                                      ║
╚══════════════════════════════════════╝
""" + RESET)

    print(CYAN + "       RZXXY SECURITY TOOLKIT" + RESET)
    print(YELLOW + "       CYBER NEON EDITION v1.0" + RESET)
    print(GREEN + "       STATUS : ONLINE" + RESET)
    print(CYAN + "       PLATFORM : iSH / PYTHON 3" + RESET)
    print("-" * 40)
    print(GREEN + "       [ SYSTEM DASHBOARD ]" + RESET)
    print("-" * 40)


def system_info():
    print(CYAN + "\n[ SYSTEM INFORMATION ]" + RESET)
    print("OS       :", platform.system())
    print("Platform :", platform.platform())
    print("Python   :", platform.python_version())
    print("Time     :", datetime.now().strftime("%Y-%m-%d %H:%M:%S"))
    input("\nPress Enter to continue...")

def about():
    print(CYAN + "\n[ ABOUT RZXXY ]" + RESET)
    print("Name    : RZXXY Security Toolkit")
    print("Version : 1.0")
    print("Purpose : Safe Security Inspection")
    print("Runtime : Python 3")
    input("\nPress Enter to continue...")

def main():
    clear()
    show_banner()
    loading_animation('RZXXY SYSTEM INITIALIZING', 3)
    while True:
        clear()
        banner()

        typing_effect("[1] System Information", 0.025)
        typing_effect("[2] Security Modules", 0.025)
        typing_effect("[3] Reports", 0.025)
        typing_effect("[4] About", 0.025)
        typing_effect("[0] Exit", 0.025)

        print("-" * 38)
        choice = input("RZXXY >> ").strip()

        if choice == "1":
            show_system_monitor()
        elif choice == "2":
            scanning_animation("RZXXY SECURITY SCANNER")
            print("\n[1] DNS Inspector")
            print("[2] HTTP Security Checker")
            print("[3] File Integrity Checker")
            print("[4] SHA256 Hash Comparison")

            module = input("\nSelect module: ").strip()

            if module == "1":
                inspect_domain()
            elif module == "2":
                check_website()
            elif module == "3":
                calculate_sha256(
                    input("Enter file path: ").strip()
                )
            elif module == "4":
                compare_sha256()
            else:
                print("Invalid module!")
                input("Press Enter...")
        elif choice == "3":
            print("\n=== RZXXY REPORTS ===")
            print("[1] Create Sample Report")
            print("[2] View Saved Reports")
            print("[0] Back")

            report_choice = input("\nSelect: ").strip()

            if report_choice == "1":
                generate_report(
                    "System Security Report",
                    "RZXXY Toolkit report system test successful."
                )
                input("\nPress Enter...")
            elif report_choice == "2":
                from pathlib import Path
                reports = sorted(Path("reports").glob("*.txt"))

                if not reports:
                    print("\nNo reports found.")
                else:
                    for report in reports:
                        print("\n---", report.name, "---")
                        print(report.read_text(encoding="utf-8"))

                input("\nPress Enter...")
            elif report_choice != "0":
                print("Invalid choice!")
                input("Press Enter...")
        elif choice == "4":
            about()
        elif choice == "0":
            print("\nGoodbye!")
            sys.exit(0)
        else:
            print(RED + "Invalid choice!" + RESET)
            input("Press Enter...")

if __name__ == "__main__":
    main()
