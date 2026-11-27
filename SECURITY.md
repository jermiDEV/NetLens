# Security Policy

NetLens is a network auditing tool. We treat reports about vulnerabilities in the project as seriously as the security of the networks it analyzes.

> Please report security issues privately. Do not open public issues for exploitable vulnerabilities.

## Supported versions

| Version | Supported |
| --- | --- |
| 1.0.x | Yes, security fixes |
| < 1.0 | No |

## Reporting a vulnerability

**Do not open a public issue** with details of an exploitable vulnerability.

Use one of these channels:

1. GitHub **Security → Report a vulnerability** (private message to maintainers).
2. Email **jermidev@gmail.com** with the subject `NetLens security: <short summary>`.

Include:

- NetLens and Windows versions;
- reproduction steps or a minimal example;
- potential impact;
- whether you can wait for a fix before disclosure.

## In scope

- Vulnerabilities in parsing nmap output, XML and network responses.
- Isolation issues in workers and QWebEngine.
- Arbitrary code execution via configuration or scan data.
- Leakage of sensitive data into logs, exports or the UI.

## Out of scope

- Scanning networks without the owner's permission.
- Behavior of nmap/Npcap unrelated to NetLens code.
- Issues in third-party libraries — please report those to their maintainers.

## Response

We acknowledge reports in a reasonable time, ask for details when needed and ship a fix in the supported release line. Credit in the release notes is available on request.
