# Lab 03 — Metasploit service validation

## Evidence provenance
Owner-provided terminal screenshots, December 3, 2026. Analysis assisted by ChatGPT. Original images are not attached to this file.

## Results
Metasploit Framework 6.5.2-dev was launched and the FTP version auxiliary module configured for the authorized lab target 192.168.56.101, TCP 2121, one thread. ICMP connectivity was restored (4/4 replies, 0% loss). The module completed scanning one host but produced no FTP version banner.

A follow-up Nmap 7.99 scan at 05:56 local time reported the host up and TCP ports 21 and 2121 filtered. Scan duration: 3.26 seconds. Earlier enumeration reported TCP 2121 open with ProFTPD 1.3.1. The difference is documented; its cause is not established. Filtered does not establish that a port is closed or that a specific firewall is responsible.

## Conclusion
Module selection, configuration, execution and cross-tool troubleshooting demonstrated. FTP version confirmation inconclusive. No exploitation demonstrated. No new vulnerability confirmed. Network isolation documentation remains pending.

## Follow-up
Review target-side interface, listening sockets and firewall configuration read-only from the VM console. Preserve isolation and do not disable protections simply to obtain a positive result.

## Retest — December 3, 2026
Owner screenshots show both machines had been assigned 192.168.56.101; Kali was pinging its own address. After correcting Kali to 192.168.56.100/24, four ICMP replies were received with zero loss and the ARP entry matched the target NIC. Target-side Nmap identified vsftpd 2.3.4 on TCP 21 and ProFTPD 1.3.1 on TCP 2121. Remote Metasploit FTP auxiliary scanner then returned the banner `220 ProFTPD 1.3.1 Server (Debian)` on TCP 2121. Service identification is now confirmed; earlier inconclusive observations are retained as troubleshooting history. No exploitation was attempted. Original images remain pending upload.
