# Universal Control Core (Layer 0) — v0

Country-neutral control families shared by virtually every data-protection and cybersecurity regime. Each Regulation Pack (Layer 1) maps its specific articles/controls onto these IDs. Each family is later translated into concrete code rules (Layer 2).

> IDs are stable (`UCC-XX`). Names may change; IDs never do.

---

## Domain A — Governance & Scope

### UCC-01 — Data Inventory & Classification
Know what personal/sensitive data you hold and label it by sensitivity.
- Typical maps: GDPR Art.30 · KSA DCC-1:2022 §2-1 · ISO 27001 A.5.12
- Example code rules: every table holding personal data has a `data_class` label; no untyped "misc" PII columns.

### UCC-02 — Roles & Accountability
Named owners for security/privacy (e.g. DPO, CISO) and documented responsibility.
- Typical maps: GDPR Art.37-39 · KSA ECC-2:2024 §1-2 · ISO 27001 A.5.2

### UCC-03 — Risk Assessment / DPIA
Assess risk before processing high-risk or sensitive data.
- Typical maps: GDPR Art.35 · NIST CSF GOVERN/IDENTIFY

---

## Domain B — Identity & Access

### UCC-04 — Authentication & MFA
Strong authentication; MFA on remote and privileged access.
- Typical maps: KSA ECC-2:2024 §2-2-3 · ISO 27001 A.8.5 · NIST PR.AA
- Example code rules: MFA enforced for admin roles; password hashing with bcrypt/argon2 (never MD5/SHA-1).

### UCC-05 — Authorization & Least Privilege
Users/services see only what they must. Row-level isolation for multi-tenant data.
- Example code rules: RLS enabled on every table containing personal data; deny-by-default; no service-role key in client code.

### UCC-06 — Session & Secret Management
Secure sessions; secrets only in env/secret stores, never in code or logs.
- Example code rules: no plaintext secrets in repo or context files; short-lived tokens; rotate on exposure.

---

## Domain C — Data Protection

### UCC-07 — Encryption in Transit
All traffic encrypted with modern TLS.
- Example code rules: TLS 1.2+ only; TLS 1.0/1.1 disabled; HSTS on.

### UCC-08 — Encryption at Rest
Personal/sensitive data encrypted when stored.
- Example code rules: DB encryption at rest on; sensitive columns/files encrypted; keys managed per crypto standard.

### UCC-09 — Cryptographic Standards
Approved algorithms, key lengths, key lifecycle.
- Typical maps: KSA NCS-1:2020 · NIST SP 800-57
- Example code rules: RSA >= 3072-bit or ECC; SHA-256+; no CBC for high-sensitivity; documented key rotation.

### UCC-10 — Data Minimization & Retention
Collect only what is needed; delete when no longer needed.
- Typical maps: GDPR Art.5 · KSA PDPL
- Example code rules: retention period per data class; automated purge job; no indefinite logs of personal data.

---

## Domain D — Privacy / Data-Subject Rights

### UCC-11 — Lawful Basis & Consent
Process only with a lawful basis; capture and honor consent where required.
- Example code rules: consent recorded with timestamp + version; withdrawal path implemented.

### UCC-12 — Data-Subject Rights (Access / Delete / Port)
Users can view, export, correct, and delete their data.
- Example code rules: account data-export endpoint; hard-delete (not just soft-delete) on erasure request.

### UCC-13 — Cross-Border Transfer
Control and document transfers of personal data outside the jurisdiction.
- Typical maps: KSA Personal Data Transfer Regulation (2024) · GDPR Ch.V
- Example code rules: data residency config; transfer destinations allow-listed and logged.

---

## Domain E — Detection & Response

### UCC-14 — Logging & Audit Trail
Security-relevant events logged, tamper-resistant, retained — without logging PII.
- Example code rules: append-only audit log for auth/money/role changes; request IDs; NEVER log personal data or secrets.

### UCC-15 — Monitoring & Alerting
Detect anomalies and unauthorized access.
- Example code rules: error tracking (e.g. Sentry); alert on repeated auth failures / unusual access.

### UCC-16 — Incident & Breach Notification
Documented procedure + statutory notification within deadlines.
- Typical maps: KSA PDPL (72h where harmful) · GDPR Art.33 (72h)
- Example code rules: incident runbook present; breach-detection signal wired to the audit log.

---

## Domain F — Build & Supply Chain

### UCC-17 — Secure SDLC
Security built into development: review, dependency scanning, tests.
- Example code rules: AI code review (e.g. CodeRabbit) on every change; dependency scan (e.g. Snyk); tests required in Definition of Done.

### UCC-18 — Third-Party / Vendor Management
Vet and document processors/sub-processors (cloud, AI APIs...).
- Typical maps: GDPR Art.28 · KSA CCC-2:2024 · ISO 27001 A.5.19
- Example code rules: list of sub-processors maintained; cloud/AI provider obligations documented.
