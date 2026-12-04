# Enterprise Network & Web Application Security Lab

I built this lab on my Mac to practice network troubleshooting, security assessment, web application testing and Python automation. My goal was to understand how security findings are identified, validated and documented rather than simply run a collection of tools.

**Initial assessment completed | December 3, 2026 | Remediation pending**

[Read the assessment report (PDF)](reports/final/enterprise-security-assessment.pdf) · [Vulnerability inventory](reports/vulnerability-inventory.md) · [Python audit script](scripts/security_audit.py) · [Technical screenshots](evidence/screenshots/)

## Assessment results

| Observation | Result |
|---|---|
| Open TCP ports | 23 |
| Documented security observations | 9 |
| Missing HTTP security headers | 5 on the tested endpoint |
| Default application credentials | Validated |
| Cleartext authentication | Observed |
| HTML injection | Confirmed at Low security |
| Output encoding | Verified for the tested input at High security |
| Python audit | Executed and results reproduced |

Open ports are not automatically vulnerabilities. The nine observations are not nine independently confirmed exploits.

## Lab architecture

```mermaid
flowchart TD
    A[macOS - UTM] --> B[Lab Network - 192.168.56.0/24]
    B --> C[Kali Linux - 192.168.56.100]
    B --> D[Metasploitable 2 - 192.168.56.101]
    C --> E[Nmap / Wireshark / Metasploit]
    C --> F[Burp Suite / Python]
    D --> G[DVWA / Apache / PHP]
    D --> H[Network Services]
```

| Component | Configuration |
|---|---|
| Host | macOS |
| Hypervisor | UTM |
| Workstation | Kali Linux ARM64 |
| Target | Metasploitable 2 |
| Application | DVWA |
| Network | 192.168.56.0/24 |

[Network configuration and verification notes](documentation/network-architecture.md)

## What I tested

**Network security:** I verified connectivity, reviewed routing and ARP information, and used Nmap to identify exposed services. I inspected HTTP traffic with Wireshark and validated an FTP service banner using Metasploit in the lab.

**Web application security:** I used Burp Suite Proxy and Repeater to inspect HTTP requests and responses. I compared DVWA source code at Low, Medium and High security levels to understand input handling and output encoding.

**Python automation:** I used Python to inspect HTTP response headers, record disclosed server information and write a JSON report. After updating the script, I ran it again from Kali and compared the output with the original report.

## Technical evidence

### Network service enumeration

![Nmap service scan](evidence/screenshots/02-nmap-service-scan.png)

Nmap identified 23 open TCP ports. Service exposure was recorded for further evaluation.

### Web application testing

![DVWA HTML injection test](evidence/screenshots/08-html-injection-low.png)

HTML injection was confirmed at Low security. JavaScript execution was not demonstrated.

### Output encoding

![DVWA output encoding at High security](evidence/screenshots/09-output-encoding-high.png)

The tested input was encoded at High security. This result does not establish protection against every possible input.

### Python security automation

![Python HTTP security audit](evidence/screenshots/13-python-security-audit.png)

The script records HTTP status, server headers and missing security headers. The JSON results were validated and reproduced.

[View all 10 technical screenshots](evidence/screenshots/)

## Run the HTTP audit in a personal lab

The script uses the Python 3 standard library. No third-party Python packages are required.

1. Set up Kali Linux and Metasploitable 2 in an isolated virtual network. Verify hypervisor isolation before testing; do not expose the vulnerable VM to a public or production network.
2. Configure the lab addresses as shown above, or adjust the TARGET constant in the script to match your authorized lab target.
3. From the repository directory on Kali, confirm connectivity and run:

```bash
ping -c 4 192.168.56.101
python3 scripts/security_audit.py
python3 -m json.tool scripts/security_report.json
```

A successful run writes to scripts/security_report.json, replacing the existing file. Preserve the original report before rerunning if you want to retain the baseline. The audit checks the HTTP root endpoint only; it is not a comprehensive vulnerability scanner or an HTTPS availability test.

[Original JSON results](scripts/security_report.json) · [Repeat-run results](evidence/security_report_retest.json)

## Lessons learned

An open port is a starting point for investigation, not proof of a vulnerability. I also learned to distinguish reflected input, rendered HTML and JavaScript execution.

Comparing the DVWA source code helped me understand why context-aware output encoding is more reliable than filtering individual HTML tags. Repeating the Python audit helped me verify that the refactored script produced consistent findings.

## Project files

| Document | Purpose |
|---|---|
| [Assessment report (PDF)](reports/final/enterprise-security-assessment.pdf) | Summary, findings, impact and remediation recommendations |
| [Assessment report (Markdown)](reports/assessment.md) | Reviewable report source |
| [Vulnerability inventory](reports/vulnerability-inventory.md) | Findings and preliminary risk ratings |
| [Network architecture](documentation/network-architecture.md) | Lab topology and network verification |
| [Testing methodology](documentation/testing-methodology.md) | Assessment approach |
| [Technical evidence](evidence/) | Screenshots, observations and test outputs |
| [Lab workbook](labs/workbook.md) | Exercise and testing notes |

## Tools

Kali Linux, UTM, Nmap, Wireshark, Metasploit Framework, Burp Suite, Python 3, Git and GitHub.

## Scope and limitations

All testing was performed against personally controlled laboratory systems. No employer, customer or production infrastructure was tested. Hypervisor isolation was not independently verified in the documented assessment.

Risk ratings are preliminary. Full OWASP coverage was not performed, JavaScript execution was not demonstrated, and comprehensive remediation and post-remediation testing remain pending.

## Author

Cedrick Lenghu

IT Infrastructure | Networking | Cybersecurity
