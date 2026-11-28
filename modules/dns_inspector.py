import socket
import ipaddress

def inspect_domain():
    print("\n=== RZXXY DNS INSPECTOR ===")

    domain = input("Enter domain: ").strip()

    if not domain:
        print("[!] Domain is required.")
        return

    try:
        results = socket.getaddrinfo(
            domain,
            None,
            socket.AF_UNSPEC,
            socket.SOCK_STREAM
        )

        addresses = sorted({
            item[4][0] for item in results
        })

        print("\n[ DNS RESULTS ]")

        for address in addresses:
            ip = ipaddress.ip_address(address)
            print(f"{ip.version} : {address}")

        print("\n[+] DNS Resolution Successful")

    except socket.gaierror:
        print("\n[!] DNS Resolution Failed")

    except Exception as error:
        print("[!] Error:", error)

    input("\nPress Enter to continue...")
