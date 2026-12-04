# Enterprise Network & Web Application Security Lab

I built this lab to develop my skills in network security, web application testing and Python automation.

The environment runs locally on my Mac using UTM, with Kali Linux as the testing workstation and Metasploitable 2 as the target.

## Lab Environment

| Component | Configuration |
|---|---|
| Host | macOS |
| Hypervisor | UTM |
| Workstation | Kali Linux ARM64 |
| Target | Metasploitable 2 |
| Application | DVWA |
| Network | 192.168.56.0/24 |
| Kali IP | 192.168.56.100 |
| Target IP | 192.168.56.101 |

## Network Architecture

```mermaid
flowchart TD
    A[macOS - UTM] --> B[Lab Network]
    B --> C[Kali Linux - 192.168.56.100]
    B --> D[Metasploitable 2 - 192.168.56.101]
    C --> E[Nmap / Wireshark / Metasploit]
    C --> F[Burp Suite / Python]
    D --> G[DVWA / Apache / PHP]
    D --> H[Network Services]
```

## What I Tested

### Network Security

I verified network connectivity, reviewed the routing table and used Nmap to identify exposed TCP services.

I used Wireshark to inspect HTTP traffic and Metasploit for controlled laboratory testing.

### Web Application Security

Using Burp Suite Proxy and Repeater, I inspected HTTP requests, authentication parameters, cookies and server responses.

I also compared DVWA source code at Low, Medium and High security levels to understand how output encoding affects application security.

### Python Automation

I used Python to automate HTTP security checks and export the results to a JSON file.

The script identifies missing security headers and collects server information.

## Assessment Results

| Observation | Result |
|---|---|
| Open TCP ports | 23 |
| Security observations | 9 |
| Missing HTTP security headers | 5 |
| Default credentials | Validated |
| Cleartext authentication | Observed |
| HTML injection | Confirmed at Low security |
| Output encoding | Verified for tested input at High security |
| JSON report | Generated and validated |

## Lessons Learned

Open ports do not necessarily indicate vulnerabilities. Each exposed service must be evaluated in context.

The DVWA tests also showed the difference between reflecting user input, rendering HTML and executing JavaScript.

Comparing the source code helped me understand why context-aware output encoding is more reliable than filtering individual HTML tags.

## Project Files

- [Network architecture](documentation/network-architecture.md)
- [Testing methodology](documentation/testing-methodology.md)
- [Security assessment](reports/assessment.md)
- [Vulnerability inventory](reports/vulnerability-inventory.md)
- [Python audit script](scripts/security_audit.py)
- [JSON results](scripts/security_report.json)
- [Technical evidence](evidence/)
- [Lab workbook](labs/workbook.md)

## Tools

- Kali Linux
- Nmap
- Wireshark
- Metasploit Framework
- Burp Suite
- Python 3
- Git and GitHub

## Scope and Limitations

All tests were conducted on personally controlled laboratory systems.

No employer, customer or production infrastructure was tested.

Risk ratings are preliminary. JavaScript execution was not demonstrated. Comprehensive remediation and retesting remain pending.

## Author

Cedrick Lenghu

IT Infrastructure | Networking | Cybersecurity