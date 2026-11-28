import urllib.request
import urllib.error
from urllib.parse import urlparse

SECURITY_HEADERS = {
    "Strict-Transport-Security": "HSTS",
    "Content-Security-Policy": "CSP",
    "X-Content-Type-Options": "Content Type Protection",
    "X-Frame-Options": "Clickjacking Protection",
    "Referrer-Policy": "Referrer Privacy",
    "Permissions-Policy": "Browser Permissions"
}


def check_website():
    print("\n=== RZXXY HTTP SECURITY CHECKER ===")

    url = input("Enter website URL: ").strip()

    if not url:
        print("[!] URL is required.")
        input("\nPress Enter...")
        return

    if "://" not in url:
        url = "https://" + url

    parsed = urlparse(url)

    if parsed.scheme != "https" or not parsed.hostname:
        print("[!] Please enter a valid HTTPS website.")
        input("\nPress Enter...")
        return

    request = urllib.request.Request(
        url,
        headers={"User-Agent": "RZXXY-Security-Toolkit/1.0"},
        method="GET"
    )

    try:
        with urllib.request.urlopen(request, timeout=10) as response:
            headers = response.headers

            print("\n[ HTTP SECURITY RESULTS ]")
            print("Status:", response.status)
            print("HTTPS : Enabled")

            for header, description in SECURITY_HEADERS.items():
                if headers.get(header):
                    print("[+] {} : PRESENT".format(description))
                else:
                    print("[-] {} : MISSING".format(description))

    except urllib.error.HTTPError as error:
        print("[!] HTTP Error:", error.code)

    except Exception as error:
        print("[!] Connection Error:", error)

    input("\nPress Enter to continue...")
