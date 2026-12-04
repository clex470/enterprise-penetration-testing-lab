# Technical evidence

Assessment date: December 3, 2026

Target: Metasploitable 2 (192.168.56.101), personal cybersecurity lab.

## Screenshots

| File | Evidence |
|---|---|
| [01](screenshots/01-network-connectivity.png) | Network connectivity |
| [02](screenshots/02-nmap-service-scan.png) | Nmap service enumeration |
| [08](screenshots/08-html-injection-low.png) | HTML injection at Low security |
| [09](screenshots/09-output-encoding-high.png) | Output encoding at High security |
| [10](screenshots/10-source-code-low.png) | Low security source code |
| [11](screenshots/11-source-code-medium.png) | Medium security source code |
| [12](screenshots/12-source-code-high.png) | High security source code |
| [13](screenshots/13-python-security-audit.png) | Python HTTP audit |
| [14](screenshots/14-json-report-validation.png) | JSON report validation |
| [15](screenshots/15-readme-network-diagram.png) | Lab network diagram |

## Test records

- [Connectivity](connectivity-test.txt)
- [ARP table](arp-table.txt)
- [Network configuration](kali-network-config.txt)
- [Routing table](kali-routing-table.txt)
- [Nmap scan](nmap-service-scan.txt)
- [Nmap observations](01-nmap-observations.md)
- [Wireshark observations](02-wireshark-observations.md)
- [Metasploit observations](03-metasploit-observations.md)
- [Burp Suite observations](04-burp-suite-observations.md)
- [HTTP headers](http-headers.txt)
- [Original audit output](../scripts/security_report.json)
- [Repeat-run audit output](security_report_retest.json)

See the [assessment report](../reports/assessment.md) and [vulnerability inventory](../reports/vulnerability-inventory.md) for conclusions and limitations. The repeat run validates script consistency, not remediation. Keep credentials, session tokens and unrelated personal or professional data out of published evidence.
