import http.client
import json
from datetime import datetime, timezone
from pathlib import Path

TARGET = "192.168.56.101"
TIMEOUT = 5
REPORT_FILE = Path(__file__).resolve().parent / "security_report.json"

SECURITY_HEADERS = [
    "Content-Security-Policy",
    "X-Frame-Options",
    "X-Content-Type-Options",
    "Referrer-Policy",
    "Permissions-Policy",
]


def audit():
    report = {
        "target": TARGET,
        "timestamp": datetime.now(timezone.utc).isoformat(),
    }

    conn = http.client.HTTPConnection(TARGET, timeout=TIMEOUT)

    try:
        conn.request("GET", "/")
        response = conn.getresponse()
        headers = {k.lower(): v for k, v in response.getheaders()}

        report["status_code"] = response.status
        report["server"] = headers.get("server", "Not disclosed")
        report["powered_by"] = headers.get("x-powered-by", "Not disclosed")
        report["transport"] = "Unencrypted HTTP"
        report["missing_security_headers"] = [
            header for header in SECURITY_HEADERS
            if header.lower() not in headers
        ]

    except (OSError, http.client.HTTPException) as error:
        report["error"] = str(error)

    finally:
        conn.close()

    return report


def main():
    report = audit()
    print(json.dumps(report, indent=4))

    if "error" in report:
        return 1

    REPORT_FILE.write_text(
        json.dumps(report, indent=4) + "\n",
        encoding="utf-8",
    )

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
