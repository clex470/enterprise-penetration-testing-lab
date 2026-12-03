# Enterprise Penetration Testing Lab

## Project Overview

Hands-on security assessment of a controlled
virtual laboratory, focusing on network security,
service enumeration, web application security,
secure code review and Python automation.

## Lab Environment

- Host: macOS
- Hypervisor: UTM
- Assessment workstation: Kali Linux ARM64
- Target: Metasploitable 2
- Application: DVWA
- Network: 192.168.56.0/24

## Tools and Technologies

- Nmap
- Wireshark
- Metasploit Framework
- Burp Suite Community Edition
- Python 3
- Linux networking
- Git and GitHub

## Assessment Results

- 23 open TCP ports identified
- 9 documented security observations
- 5 missing HTTP security headers
- Default credentials validated
- Unencrypted authentication observed
- HTML injection confirmed
- Output encoding controls evaluated
- Automated JSON security report generated

## Technical Skills Demonstrated

- Network reconnaissance
- Network troubleshooting
- Packet analysis
- Vulnerability assessment
- HTTP request and response analysis
- Secure code review
- Python security automation
- Risk assessment and remediation
- Technical documentation

## Repository Structure

- documentation/ : Architecture and methodology
- evidence/ : Technical assessment results
- reports/ : Security findings and recommendations
- scripts/ : Python security automation

## Documentation

- [Network Architecture](documentation/network-architecture.md)
- [Testing Methodology](documentation/testing-methodology.md)
- [Vulnerability Inventory](reports/vulnerability-inventory.md)
- [Python Security Audit](scripts/security_audit.py)
- [JSON Assessment Results](scripts/security_report.json)

## Scope and Limitations

All testing was conducted against personally
controlled laboratory systems.

No corporate or production systems were tested.
Risk ratings are preliminary.
Open ports do not automatically imply vulnerabilities.
JavaScript execution was not demonstrated.

