# Security Policy

The security and responsible handling of information are important to ARVILO. This document explains the project's current security status and how to report a suspected vulnerability.

## 1. Project security status

ARVILO is an early-stage project under active development and is not intended for production use.

| Item | Current position |
|---|---|
| Project maturity | Early development; architecture and codebase are being established. |
| Security certification | No security certification has been completed. |
| Independent security audit | No independent security audit has been completed. |
| Stable supported releases | No stable supported releases are currently available. |
| Security maintenance commitments | Formal maintenance commitments have not yet been established. |

Do not rely on ARVILO to protect sensitive production data or to operate as a trusted public service.

## 2. Reporting a vulnerability

Please report suspected security vulnerabilities privately through GitHub's private vulnerability reporting feature for this repository.

**[Report a vulnerability privately](https://github.com/Veriklar-Nexus/arvilo/security/advisories/new)**

Do not publish vulnerability details, exploit instructions, credentials, access tokens, private keys or personal information in public issues, discussions, pull requests or other public channels.

If the private reporting option is unavailable to you, use the repository owner's [GitHub profile](https://github.com/Veriklar-Nexus) to request a private reporting route. Keep that public request brief and do not include technical details, reproduction steps, affected secrets, personal data or attachments. Share technical details only after a private channel has been confirmed.

The general contributor email is not designated as a security-reporting inbox. Do not send vulnerability details there unless the repository owner explicitly confirms that it is an appropriate private channel.

### What to include in a private report

A useful report may include:

| Information | What to provide |
|---|---|
| **Affected area** | The component or feature involved and, if known, the relevant version or commit. |
| **Potential impact** | A concise explanation of what could happen. |
| **Reproduction details** | Steps or evidence, provided privately and only where safe. |
| **Supporting material** | Relevant logs or files with secrets and personal information removed. |
| **Workaround** | Any mitigation you know of, if applicable. |

Please share only the information needed to explain and investigate the issue. Never send live credentials or unrelated personal data.

## 3. Coordinated disclosure

Please allow reasonable time for investigation and coordinated handling before disclosing a vulnerability publicly.

Reports will be reviewed as project capacity allows. No response time, remediation deadline or service level is guaranteed. Please do not assume that a report has been received or resolved until this has been confirmed through the private communication channel.

## 4. Supported versions

There are currently no stable supported releases. Development builds may change frequently and are not covered by a formal security maintenance commitment.

This policy may be updated as the project matures and release support is established.

## 5. Security limitations and safe use

ARVILO is under active development. Security-sensitive behavior may be incomplete, may change and may not have been independently verified.

- Do not place real credentials or sensitive production information in source code, examples, test data, logs or public reports.
- Do not expose development installations as trusted public services.
- Treat successful installation or passing tests as functional checks, not as proof of security.
- Review the permissions and behavior of tools, dependencies and integrations before using them.
- If a secret is exposed, treat it as compromised and revoke or rotate it. Removing the visible copy alone is not sufficient.

## 6. Third-party components

Dependencies, bundled runtimes and third-party materials may introduce security or licensing risks. Their presence in the development repository should not be interpreted as a guarantee that every component has been independently audited.

Report suspected vulnerabilities in third-party components through the private reporting route above when they affect ARVILO or its use.

## 7. Policy updates

This policy may change as ARVILO develops, release practices mature and security processes become more established. Please refer to this document for the current reporting guidance.

---

For general collaboration enquiries, see [CONTRIBUTING.md](CONTRIBUTING.md). Security reports must use the private reporting route described above.