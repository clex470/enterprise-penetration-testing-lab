import http.client
import json
from datetime import datetime, timezone

TARGET = "192.168.56.101"

SECURITY_HEADERS = [
    "Content-Security-Policy",
    "X-Frame-Options",
    "X-Content-Type-Options",
    "Referrer-Policy",
    "Permissions-Policy"
]

report = {
    "target": TARGET,
    "timestamp": datetime.now(timezone.utc).isoformat()
}

connection = http.client.HTTPConnection(TARGET, timeout=5)

try:
    connection.request("GET", "/")
    response = connection.getresponse()
    headers = dict(response.getheaders())
    headers = {k.lower(): v for k, v in headers.items()}

    report["status_code"] = response.status
    report["server"] = headers.get("server", "Not disclosed")
    report["powered_by"] = headers.get("x-powered-by", "Not disclosed")
    report["transport"] = "Unencrypted HTTP"
    report["missing_security_headers"] = [
        h for h in SECURITY_HEADERS
        if h.lower() not in headers
    ]

except (OSError, http.client.HTTPException) as error:
    report["error"] = str(error)

finally:
    connection.close()

print(json.dumps(report, indent=4))

with open("security_report.json", "w") as file:
    json.dump(report, file, indent=4)
