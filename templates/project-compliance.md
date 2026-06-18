---
# Project Adapter (Layer 4) — copy this into each project as compliance.md
project: "<project name>"
jurisdictions:           # which packs apply
  - KSA
processes_personal_data: true
processes_sensitive_data: false
stack:
  frontend: "Next.js (App Router)"
  backend: "FastAPI"
  data: "Supabase (Postgres)"
  ai: "Gemini"
cloud_providers:
  - Supabase
  - Google (Gemini API)
---

# <Project> — Compliance Adapter

This project follows the **Compliance Engine**. This file only records what is project-specific; the rules themselves live in the engine + the KSA pack.

> **Tip:** scaffold the project itself with the companion **Asas — AI Project Starter Kit**
> (https://github.com/rhino257/Asas-AI-Project-Starter-Kit): it sets up AGENTS.md, database-schema.md,
> MEMORY.md and the rest so the AI builds reliably. Asas = builds *correctly*; Mithaq = builds *compliantly*.

## Applicable controls
Based on `applies_when` + the jurisdictions above, these Universal Control Core families apply:
UCC-01, UCC-04, UCC-05, UCC-06, UCC-07, UCC-08, UCC-09, UCC-10, UCC-11, UCC-12, UCC-13, UCC-14, UCC-15, UCC-16, UCC-17, UCC-18.

## Project mapping (fill in)
| Control | How THIS project satisfies it | Status |
|---|---|---|
| UCC-05 Authorization | RLS on every table with personal data; service-role key backend-only | |
| UCC-08 Encryption at rest | Supabase encryption on; document files encrypted | |
| UCC-14 Logging | audit_log table; no PII in logs | |
| UCC-16 Breach notification | incident runbook + 72h procedure (PDPL) | |

## Known gaps / TODO
- (list open compliance items here)
