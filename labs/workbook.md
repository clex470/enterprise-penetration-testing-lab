# Lab workbook

## Setup
Use Kali and Metasploitable 2 on an isolated host-only virtual network. Do not bridge the vulnerable VM to a real network. Install Juice Shop locally, bound to loopback only. On Apple Silicon, legacy x86 virtual machines may require emulation. Record actual addresses and software versions before testing.

Resources: https://www.kali.org/get-kali/ ; https://docs.rapid7.com/metasploit/metasploitable-2/ ; https://owasp.org/www-project-juice-shop/ ; https://portswigger.net/web-security

## 1. Nmap
Scenario: inventory the approved Linux server's exposed services. Confirm the target address from the VM console. Run `nmap -sV -oN evidence/nmap-scan.txt 192.168.56.101` after replacing the example address with the actual authorized lab address. Record listening services and distinguish exposure from confirmed vulnerability. Capture a screenshot.

## 2. Wireshark
Scenario: determine whether the lab web service uses plaintext HTTP. Capture only on the lab interface. Browse the test page, stop capture, and filter `http`. Inspect a GET request and response. Record what was visible; redact any tokens. Capture a screenshot.

## 3. Burp Suite
Scenario: examine storefront request handling. Open Burp's built-in browser, visit the local Juice Shop, browse products with fictional data, and inspect Proxy HTTP history. Send a harmless product search request to Repeater; compare normal search values and status codes. Record observations, not unsupported vulnerability claims.

## 4. Metasploit
Scenario: corroborate service inventory. In msfconsole, review auxiliary modules and select `auxiliary/scanner/ftp/ftp_version` only if the lab server exposes FTP. Set RHOSTS to the approved lab address, review options and run. Compare results to Nmap; research vendor advisories. This is service validation, not exploitation.

## 5. OWASP
Complete beginner exercises in access control, injection and authentication at the authorized Web Security Academy: https://portswigger.net/web-security. Save actual completion screenshots, exercise titles, root cause and mitigation. Map each finding to the relevant OWASP Top 10 category: https://owasp.org/Top10/.

## 6. Reporting
Use the report template to record expected and observed behavior, evidence, risk, remediation, and retest status. Do not mark a finding confirmed without evidence. Separate training-platform exercises from local assessment results.
