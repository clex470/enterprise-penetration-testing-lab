# Lab 04 — Burp Suite Proxy and Repeater

## Scope and evidence
Owner-provided screenshots dated December 3, 2026. Testing against the intended Metasploitable 2 laboratory asset, 192.168.56.101. Analysis assisted by ChatGPT. Network isolation documentation and original image uploads remain pending.

## Methodology
Burp Suite Community Edition 2026.11.2 was installed on Kali. Its embedded browser failed to launch, so the owner configured Firefox to use the local HTTP proxy listener 127.0.0.1:8080. HTTP history displayed two GET requests to the root endpoint with status 200 and recorded length 1124 bytes. The owner transferred a request to Repeater and replayed it successfully.

## Response evidence
HTTP/1.1 200 OK; Server: Apache/2.2.8 (Ubuntu) DAV/2; X-Powered-By: PHP/5.2.4-2ubuntu5.10; Content-Type: text/html; Content-Length: 891. The response shows seven headers. The root page also displays default lab login credentials, which are deliberately not reproduced here.

## Findings
- PT-001: Plaintext HTTP confirmed, corroborating Wireshark evidence. Recommend HTTPS/TLS.
- PT-002: Server and runtime version disclosure. Minimize unnecessary banner details.
- PT-003: Legacy software components identified by banners; exact patch status and applicable vulnerabilities require verification. Upgrade to supported releases.
- PT-004: CSP, X-Frame-Options and X-Content-Type-Options not observed on the tested root response. Assess applicability and configure appropriate protections; absence alone does not demonstrate exploitability.
- PT-005: Default laboratory credentials disclosed in the root page. Remove credential disclosures and change default passwords in production systems. This is intentional in the training image; no Burp authentication test was performed.

## Limitations
No exploitation or automated vulnerability scan performed. No severity scores assigned without impact assessment. Observations apply to the tested endpoint, not every application. Original screenshot uploads remain pending. Restore Firefox proxy settings after lab use.
