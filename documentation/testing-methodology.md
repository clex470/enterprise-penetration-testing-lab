# Security Assessment Methodology

## 1. Scope

Authorized personal cybersecurity laboratory.
Target: Metasploitable 2
IP Address: 192.168.56.101
Assessment date: December 3, 2026

## 2. Network Reconnaissance

Tool: Nmap
Result: 23 open TCP ports identified.
Service detection and enumeration performed.

## 3. Network Traffic Analysis

Tool: Wireshark
HTTP traffic captured and analyzed.
Unencrypted communication observed.

## 4. Service Validation

Tool: Metasploit Framework
FTP service banner validated.
ProFTPD 1.3.1 identified.

## 5. Web Application Assessment

Tool: Burp Suite
HTTP requests and responses analyzed.
Authentication requests inspected.
Default credentials validated.
Security headers assessed.

## 6. Secure Code Review

Application: DVWA
HTML injection confirmed at Low security.
Output encoding tested at High security.
Low, Medium and High source code compared.

## 7. Security Automation

Tool: Python 3
Automated HTTP security checks performed.
JSON assessment report generated and validated.

## 8. Reporting and Remediation

Document security observations.
Identify root causes.
Evaluate potential business impact.
Recommend appropriate security controls.

## 9. Limitations

No production systems were tested.
Full OWASP coverage was not performed.
JavaScript execution was not demonstrated.
Open ports do not automatically imply vulnerabilities.
