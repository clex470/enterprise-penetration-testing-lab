# Enterprise Network & Web Application Security Lab

**Status: portfolio starter; hands-on assessment pending.**

## Scenario
A fictional retailer requests an authorized pre-deployment review of an internal Linux server and a deliberately vulnerable storefront. The objective is to identify exposed services, inspect network traffic, assess web controls, validate findings and recommend remediation.

## Scope
Only personally controlled, isolated lab systems and authorized training exercises. No production assets, employer systems, real credentials or customer data. Stop testing if unexpected impact occurs.

## Architecture
```mermaid
flowchart TD
    K[Kali testing workstation] --> N[Host-only lab network]
    N --> M[Metasploitable 2]
    K --> J[Local OWASP Juice Shop]
```

## Workflow
| Activity | Tool | Evidence | Status |
|---|---|---|---|
| Service discovery | Nmap | Scan output and screenshot | Pending |
| HTTP traffic review | Wireshark | Redacted packet screenshot | Pending |
| Web request inspection | Burp Suite | Redacted HTTP history and Repeater screenshot | Pending |
| Service corroboration | Metasploit | Auxiliary module output | Pending |
| Web vulnerability exercises | OWASP / Web Security Academy | Completed exercise screenshots | Pending |
| Risk and remediation | Assessment report | Verified findings | Pending |

See [lab instructions](labs/workbook.md), [report template](reports/assessment.md), and [evidence guidance](evidence/README.md).

## Limitations
This repository is a prepared lab workbook, not a claim of completed testing or professional client work. No scan results or screenshots have been fabricated. Metasploit service checks do not establish exploitation.
