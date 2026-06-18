# Example — OCR SaaS (sanitized worked example)

> **This is a reference example, not a real project.** It shows the Compliance Engine applied
> end-to-end to a typical OCR SaaS on the Next.js + FastAPI + Supabase stack, under the KSA pack.
>
> ⚠️ Contains **no real secrets, no real data, no real customer info** — only illustrative,
> generic values. Safe to publish in an open-source repo.

## Purpose

This example is the engine's **proof of universality** (“dogfooding”): if the engine can take a
realistic project and produce a complete, verifiable compliance picture, it works for others too.

## What's here

| File | What it demonstrates |
|---|---|
| `compliance.md` | The Layer-4 adapter filled in (project facts + control mapping) |
| `data-inventory.yaml` | UCC-01 data inventory (table → classification → basis → retention) |
| `vendors.yaml` | UCC-18 processor register (Supabase, Gemini, storage) |
| `compliance.json` | The OPA input manifest — declared facts for policy-as-code |
| `db/schema.sql` | Sanitized schema with RLS enabled on every PII table (UCC-05) |

## How to verify this example

```bash
# Static code/config checks (from repo root)
python3 ../../engine/verification/checks/run_checks.py --target . --pack ksa

# Policy-as-code (declared facts)
opa eval -d ../../engine/verification/policies/compliance.rego \
  -i compliance.json 'data.compliance.deny'   # expect: [] (empty = compliant)
```

## How to reuse for YOUR project

1. Copy `compliance.md`, `data-inventory.yaml`, `vendors.yaml` into your project root.
2. Replace every value with your real (project) facts — keep secrets out of git.
3. Generate `compliance.json` from those facts.
4. Wire `engine/verification/ci/compliance-ci.yml` into your CI.
