import sys
import time


GREEN = "\033[92m"
CYAN = "\033[96m"
RESET = "\033[0m"
BOLD = "\033[1m"


def typing_effect(text, delay=0.035):
    for char in text:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(delay)
    print()


def loading_animation(label="Initializing RZXXY", duration=2):
    print(f"\n{CYAN}{label}{RESET}")

    for i in range(21):
        percent = i * 5
        bar = "█" * i + "░" * (20 - i)

        sys.stdout.write(
            f"\r{GREEN}[{bar}] {percent:3d}%{RESET}"
        )
        sys.stdout.flush()
        time.sleep(duration / 20)

    print("\n")


def show_banner():
    print(f"""{GREEN}{BOLD}
██████╗ ███████╗██╗  ██╗██╗  ██╗██╗   ██╗
██╔══██╗╚══███╔╝╚██╗██╔╝╚██╗██╔╝╚██╗ ██╔╝
██████╔╝  ███╔╝  ╚███╔╝  ╚███╔╝  ╚████╔╝
██╔══██╗ ███╔╝   ██╔██╗  ██╔██╗   ╚██╔╝
██║  ██║███████╗██╔╝ ██╗██╔╝ ██╗   ██║
╚═╝  ╚═╝╚══════╝╚═╝  ╚═╝╚═╝  ╚═╝   ╚═╝
{RESET}{CYAN}       SECURITY TOOLKIT v1.0{RESET}
""")


def scanning_animation(label="Scanning"):
    frames = ["|", "/", "-", "\\"]

    print(f"\n{CYAN}{label}{RESET}")

    for i in range(20):
        frame = frames[i % len(frames)]
        sys.stdout.write(f"\r{GREEN}[{frame}] Scanning...{RESET}")
        sys.stdout.flush()
        time.sleep(0.12)

    print(f"\r{GREEN}[✓] Scan Complete!       {RESET}")


def blinking_cursor(text="RZXXY >> "):
    print(f"\n{CYAN}{text}{RESET}", end="")
    sys.stdout.flush()

    for _ in range(6):
        sys.stdout.write("█")
        sys.stdout.flush()
        time.sleep(0.4)
        sys.stdout.write("\b \b")
        sys.stdout.flush()
        time.sleep(0.4)

    print()
