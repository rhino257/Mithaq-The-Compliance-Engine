---
# Project Adapter (Layer 4) — SANITIZED EXAMPLE
project: "OCR SaaS (example)"
jurisdictions:
  - KSA
processes_personal_data: true
processes_sensitive_data: true     # financial data extracted from documents
stack:
  frontend: "Next.js (App Router)"
  backend: "FastAPI"
  data: "Supabase (Postgres)"
  ai: "Gemini"
cloud_providers:
  - Supabase
  - Google (Gemini API)
crypto_level: advanced             # NCS-1:2020 — financial/sensitive data
---

# OCR SaaS (example) — Compliance Adapter

This project follows the **Compliance Engine**. This file records only project-specific facts;
the rules live in `engine/` + `packs/ksa/`.

## Applicable controls
UCC-01 … UCC-18 (all families apply: personal + sensitive data, cloud, AI processor, cross-border).

## Project mapping
| Control | How THIS project satisfies it | Status |
|---|---|---|
| UCC-01 Inventory | `data-inventory.yaml` lists all PII tables | ✅ |
| UCC-04 Auth & MFA | Supabase Auth; MFA enforced for admin | ✅ |
| UCC-05 Authorization | RLS owner-only on every PII table; service-role backend-only | ✅ |
| UCC-06 Secrets | env-only; KMS for field key; rotation policy | ⚠️ rotate keys |
| UCC-07 In transit | TLS 1.2+, HSTS | ✅ |
| UCC-08 At rest | Supabase encryption + AES-256-GCM for sensitive fields | ✅ |
| UCC-09 Crypto | AES-256-GCM, SHA-384, CSPRNG; no banned primitives | ✅ |
| UCC-10 Retention | retention_days + purge job per table | ✅ |
| UCC-11 Lawful basis | contract basis; privacy notice live | ✅ |
| UCC-12 DSAR | access/correct/delete/withdraw endpoints | ✅ |
| UCC-13 Cross-border | Gemini transfer declared + minimized | ⚠️ verify region |
| UCC-14 Logging | audit_log; no PII in logs; 12-mo retention | ✅ |
| UCC-16 Breach | runbook + SDAIA ≤72h procedure | ✅ |
| UCC-18 Vendors | `vendors.yaml` complete | ✅ |

## Known gaps / TODO (example)
- Rotate the Gemini API keys (R-06-3).
- Confirm Gemini inference region vs. NDMO localization obligation (R-13-3, `VERIFY`).
- Add frontend tests for unauthorized-access paths (R-17-4).
