# Production-Readiness Checklist (Layer 3)

> The human + automated gate before deploy. Map each item to its rule ID.
> A box stays unchecked until there is **evidence** (a passing check, a test, a doc, a screenshot).

Legend: 🤖 = enforced by `run_checks.py` / OPA · 👤 = human verification · 📦 = artifact/doc required

## Security & crypto
- [ ] 🤖 No banned crypto primitives (MD5/SHA-1/plain-SHA-256/ECB/`Math.random`/DES/RC4) — R-09-8
- [ ] 👤 Crypto level chosen (MODERATE/ADVANCED) and AES-256 + AEAD used for sensitive data — R-09-1/2
- [ ] 👤 CSPRNG everywhere keys/tokens are generated — R-09-6
- [ ] 🤖 TLS 1.2+ only, HSTS on, no downgrade — R-07-1/2
- [ ] 👤 Data encrypted at rest (DB + storage bucket) — R-08-1

## Identity & access
- [ ] 🤖 RLS enabled on every PII table, default-deny — R-05-1/3
- [ ] 🤖 `service_role` key absent from frontend bundle — R-05-4
- [ ] 👤 MFA enforced for all privileged accounts — R-04-2
- [ ] 👤 Global auth dependency; no unauthenticated mutation endpoints — R-04-3

## Secrets
- [ ] 🤖 No hardcoded secrets; all via env — R-06-1
- [ ] 🤖 No secret in any `NEXT_PUBLIC_*` var — R-06-2
- [ ] 👤 **Exposed Gemini keys rotated** (carry-over action item) — R-06-3

## Privacy / PDPL
- [ ] 📦 `data-inventory.yaml` complete (classification, basis, retention) — R-01-1
- [ ] 🤖 Lawful basis on every PII table — R-11-1 (OPA)
- [ ] 🤖 Data-subject rights implemented (access/correct/delete/withdraw) — R-12-1 (OPA)
- [ ] 🤖 Retention + automated purge on every PII table — R-10-2 (OPA)
- [ ] 👤 Privacy policy + collection notice live — R-11-2
- [ ] 🤖 Cross-border transfers declared with a basis (Gemini region!) — R-13-1 (OPA)
- [ ] 👤 NDMO data-localization obligation checked `VERIFY` — R-13-3

## Detection & response
- [ ] 🤖 No PII in logs — R-14-1
- [ ] 🤖 Log retention ≥ 12 months — R-14-3 (OPA)
- [ ] 📦 Immutable audit_log for security events — R-14-2
- [ ] 📦 Incident-response runbook exists — R-16-1
- [ ] 🤖 Breach notification path declared (SDAIA ≤ 72h) — R-16-2 (OPA)
- [ ] 👤 Quarterly vuln scan scheduled — R-15-2

## Secure build
- [ ] 🤖 CI gate: secret scan + SAST + dep scan + banned-crypto grep — R-17-1
- [ ] 👤 No direct pushes to main; PR review required — R-17-3
- [ ] 👤 Each endpoint has an unauthorized-access test — R-17-4
- [ ] 📦 `vendors.yaml` complete (Gemini, Supabase, storage) — R-18-1

## Sign-off
- [ ] 👤 All blocking checks green (`run_checks.py` exit 0 + OPA `deny` empty)
- [ ] 👤 Human security review done
- [ ] 👤 Legal/DPO sign-off (compliance is not proven by tools alone — see DISCLAIMER)
