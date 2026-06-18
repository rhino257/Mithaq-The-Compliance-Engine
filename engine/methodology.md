# Methodology — how the engine is built and extended

This is the repeatable process. Follow it to add any country or translate any control to code.

---

## 1. Adding a new Regulation Pack (crosswalk method)

For each law/framework (e.g. PDPL, GDPR):

1. **Identify the requirements** — list each article/control with its exact reference and version/date.
2. **Crosswalk to the Universal Control Core** — map each requirement to one or more `UCC-XX` IDs. One requirement may map to several; several may map to one.
3. **Record the relationship** — note whether it is an exact match, a subset, or stricter than the core.
4. **Capture pack-specific extras** — anything with no UCC home (e.g. KSA Saudization of cybersecurity roles, KSA managed-SOC residency) becomes a pack-only control.
5. **Cite versions. Never fabricate a control number.** If unsure, tag `VERIFY`.

Result: `packs/<country>/<framework>.md` — a table of `requirement -> UCC-XX -> relationship -> notes`.

---

## 2. Translating a control to a code rule (Layer 2)

The heart of the engine. For each control, answer:

- **What does the law require?** (one sentence, cited)
- **What is the concrete code rule?** (checkable, stack-specific)
- **How do we verify it?** (test / lint / OPA policy / manual check)

Example:

| Law says | Code rule | Verify |
|---|---|---|
| Protect personal data with appropriate encryption (UCC-08) | All PII columns encrypted at rest; TLS 1.2+ enforced | DB setting check + TLS scan |
| Breach notification within 72h (UCC-16) | Incident runbook + breach signal wired to audit_log | Runbook file exists + test fires alert |

---

## 3. The control file format

Every control (core or pack) is one Markdown file with YAML frontmatter. See `control-template.md`.

- **Frontmatter (machine-readable):** id, title, domain, severity, applies_when, maps_to.
- **Body (human + AI readable):** intent, why it matters, code rules, verification, references.

This hybrid keeps it simple for the AI to read AND processable by tools — without the weight of full OSCAL. OSCAL export can be generated later from the frontmatter if needed.

---

## 4. Scope discipline (the golden rule)

Do **not** try to cover every country at once. Ship the engine + **one** complete pack (KSA), validate on a real project, then add packs one at a time. Breadth without depth produces hallucination; depth-first produces trust.
