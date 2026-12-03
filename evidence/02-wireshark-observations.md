# Lab 02 — HTTP traffic analysis

## Evidence provenance
Owner-provided Wireshark screenshot, December 2, 2026 local time. Analysis assisted by ChatGPT. Original screenshot not attached to this Markdown file.

## Observations
Capture interface: eth0. Display filter: http. Total captured packets: 30; displayed: 4 (13.3%). Client: 192.168.56.100; server: 192.168.56.101.

| Frame | Direction | Observation |
|---|---|---|
| 11 | Client to server | GET / HTTP/1.1 |
| 19 | Server to client | HTTP/1.1 200 OK |
| 21 | Client to server | GET /favicon.ico HTTP/1.1 |
| 23 | Server to client | HTTP/1.1 404 Not Found |

Frame 11 shows readable HTTP request bytes, including the request line and Host header. TCP destination port 80 is visible in the packet bytes.

## PT-001 — Unencrypted HTTP communication
Plaintext HTTP was observed. Potential impact is disclosure or modification of communications by a party able to observe or interfere with traffic. No sensitive data or credentials were demonstrated. Severity remains pending business impact assessment. Relevant OWASP category: Cryptographic Failures.

## Remediation and retest
Configure HTTPS with appropriate TLS and certificates, redirect HTTP to HTTPS where appropriate, and repeat the capture to verify encrypted application traffic. Retest not performed.

## Limitations
No exploitation or interception of third-party traffic demonstrated. Network isolation checks remain to be documented. The 404 response alone is not a vulnerability.
