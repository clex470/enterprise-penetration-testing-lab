# Enterprise Network & Web Application Security Assessment

| Report Information | Details |
|---|---|
| Author | Cedrick Lenghu |
| Assessment Date | December 3, 2026 |
| Report Version | 1.0 |
| Environment | Personal Cybersecurity Lab |
| Status | Initial assessment completed |
| Remediation | Pending |

## Executive Summary

This project evaluates the security posture of a deliberately vulnerable Linux server and web application in a controlled virtual laboratory.

The assessment identified 23 open TCP ports, nine security observations and five missing HTTP security headers on the tested endpoint.

Testing focused on network service enumeration, authentication security, HTTP traffic analysis, application security, source code review and Python automation.

## Scope

- Assessment workstation: Kali Linux ARM64
- Target: Metasploitable 2
- Web application: DVWA
- Hypervisor: UTM
- Network: 192.168.56.0/24
- Assessment IP: 192.168.56.100
- Target IP: 192.168.56.101

No corporate or production systems were tested.

## Testing Methodology

Network connectivity and exposed services were assessed using Linux networking utilities and Nmap. Wireshark was used for packet analysis, Metasploit for controlled laboratory testing, and Burp Suite for HTTP request and response inspection.

DVWA source code was reviewed at Low, Medium and High security levels to evaluate input handling and output encoding.

## Key Findings

- Unencrypted HTTP communication and authentication.
- Valid default application credentials.
- Disclosure of software versions and default credentials.
- Legacy server-side software components.
- Missing HTTP security headers.
- Improper output encoding at Low security.
- Network service exposure requiring further evaluation.

The detailed findings register is available in the [Vulnerability Inventory](https://github.com/clex470/enterprise-penetration-testing-lab/blob/main/reports/vulnerability-inventory.md).
## Security Automation

A Python script was implemented to inspect HTTP responses, identify disclosed software versions, detect missing security headers and generate structured JSON assessment results.

The script and its output are available in the scripts directory.

## Potential Business Impact

In a production environment, comparable weaknesses could contribute to unauthorized access, credential exposure, application manipulation and increased attack surface.

Actual business impact would depend on asset criticality, network accessibility and existing security controls.

## Remediation Recommendations

1. Replace default credentials and remove credential disclosures.
2. Enforce HTTPS for authentication and application traffic.
3. Upgrade unsupported software components.
4. Disable unnecessary network services.
5. Implement appropriate HTTP security headers.
6. Apply context-aware output encoding.
7. Perform follow-up security testing after remediation.

## Validation and Limitations

HTML injection was confirmed at Low security. Output encoding was verified for the tested input at High security.

JavaScript execution was not demonstrated. Full OWASP coverage was not performed. Open ports do not automatically constitute vulnerabilities.

Risk ratings are preliminary and context-dependent. Comprehensive remediation and retesting remain pending.

## Conclusion

This laboratory demonstrates practical experience in network security assessment, web application testing, secure code review, security automation, technical documentation and risk-based remediation planning.
