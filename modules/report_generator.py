from pathlib import Path
from datetime import datetime

REPORT_DIR = Path("reports")


def generate_report(title, content):
    REPORT_DIR.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    filename = REPORT_DIR / f"report_{timestamp}.txt"

    report = f"""
RZXXY SECURITY TOOLKIT
======================

Report: {title}
Date: {datetime.now()}

{content}

======================
End of Report
"""

    filename.write_text(report, encoding="utf-8")

    print(f"\n[+] Report saved: {filename}")
    return filename
