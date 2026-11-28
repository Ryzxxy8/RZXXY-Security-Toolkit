import hashlib
from pathlib import Path


def calculate_sha256(file_path):
    path = Path(file_path)

    if not path.is_file():
        print("[!] File not found.")
        return

    sha256 = hashlib.sha256()

    try:
        with path.open("rb") as file:
            for chunk in iter(lambda: file.read(4096), b""):
                sha256.update(chunk)

        print("\n=== RZXXY FILE INTEGRITY ===")
        print("File :", path.name)
        print("Size :", path.stat().st_size, "bytes")
        print("SHA256:")
        print(sha256.hexdigest())

    except OSError as error:
        print("[!] File Error:", error)

    input("\nPress Enter to continue...")


def compare_sha256():
    print("\n=== SHA256 HASH COMPARISON ===")

    first = input("Enter first SHA256: ").strip().lower()
    second = input("Enter second SHA256: ").strip().lower()

    if len(first) != 64 or len(second) != 64:
        print("[!] Invalid SHA256 length.")
    elif any(c not in "0123456789abcdef" for c in first + second):
        print("[!] Invalid SHA256 characters.")
    elif first == second:
        print("[+] MATCH: Hashes are identical.")
    else:
        print("[-] DIFFERENT: Hashes do not match.")

    input("\nPress Enter to continue...")
