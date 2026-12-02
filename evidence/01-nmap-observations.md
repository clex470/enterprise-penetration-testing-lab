# Lab 01 — Network service enumeration

## Evidence provenance
Repository owner supplied a screenshot of Nmap service detection from Kali Linux against the intended Metasploitable 2 lab. The screenshot is cropped; the command and target IP are not visible in this particular capture. Earlier screenshots establish the configured target address (192.168.56.101) and successful connectivity (4/4 ICMP replies, 0% loss). Full scan output and network isolation checks remain pending.

## Observed results
Nmap reported one host up and a scan duration of 12.13 seconds. Nineteen open TCP ports are visible in the supplied image. Observed services include DNS, HTTP, RPC, Samba, legacy remote administration, Java RMI, NFS, FTP, database services, VNC, X11, IRC and Tomcat. Several banners identify legacy software. The scan also labels a service as a Metasploitable root shell; this is a scanner classification, not evidence that a shell was accessed.

## Risk and remediation
Review service necessity, remove unnecessary legacy remote administration services, restrict database and file-sharing access, replace plaintext communication with encrypted alternatives, and upgrade unsupported software. Validate each finding against configuration and vendor documentation before assigning severity.

## Limitations
No exploitation was demonstrated. The screenshot itself is not attached to this Markdown file. Total open ports cannot be determined from the cropped image. Network isolation remains to be documented. These observations are based on owner-provided evidence and interpreted with ChatGPT assistance.
