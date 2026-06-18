# Mithaq — The Compliance Engine

> *Mithaq (ميثاق) — “covenant”: a promise that software keeps the law from its first line.*

> An **AI-native, open-source engine that helps AI write *compliant* code from the first line** — not a tool that audits systems after they are built.

Most compliance tooling today either **assesses** finished systems (SCF, NIST OSCAL) or **enforces** infrastructure policy (OPA). This project fills a different gap: it gives an AI coding agent the rules it needs to **build** software that satisfies data-protection and cybersecurity law *by design*.

---

## Core idea: separate the LAW from the PROJECT

The engine is built in layers so it works for **any country** and **any project** without rebuilding:

```
Layer 0  Universal Control Core   country-neutral control families (the spine)
Layer 1  Regulation Packs         each law crosswalked to the core (KSA first, then EU, ...)
Layer 2  Code-Rule Library        each control -> concrete code rule per tech stack
Layer 3  Verification             checklist + policy-as-code + tests that PROVE compliance
Layer 4  Project Adapter          a thin file inside each project that wires it all together
```

Why this works for every country: a privacy law in any nation asks for the **same control families** (encryption, breach notification, data-subject rights, logging...). Only the *details* differ — and those live in the Regulation Packs. This is the globally-accepted **crosswalk mapping** method.

---

## Format

- Every control is a **Markdown file with a YAML frontmatter** header.
  - YAML frontmatter = machine-readable metadata (id, mapped regulations, severity, applies-when).
  - Markdown body = human + AI readable (intent, why, concrete code rules, verification).
- Verification layer adds **policy-as-code (OPA / tests / linters)** to enforce, not just describe.
- Optional future: export to **OSCAL** for enterprise tool interoperability.

---

## Repository structure

```
compliance-engine/
├── README.md                       # this file
├── DISCLAIMER.md                   # limits & intended use
├── CONTRIBUTING.md                 # how to add a country pack
├── engine/
│   ├── universal-control-core.md   # Layer 0 - the ~18 universal control families
│   ├── methodology.md              # how to crosswalk a law + translate to code rules
│   └── control-template.md         # the YAML+Markdown format for one control
├── packs/
│   └── ksa/                        # Layer 1 - Saudi Arabia (seeded next)
│       └── README.md
└── templates/
    └── project-compliance.md       # Layer 4 - thin per-project adapter
```

---

## Status

- [x] Layer 0 — Universal Control Core (v0 draft)
- [x] Methodology + control format
- [x] Project adapter template
- [ ] Layer 1 — KSA pack (PDPL / ECC-2:2024 / DCC-1:2022 / NCS-1:2020 / CCC-2:2024)
- [ ] Layer 2 — Code-Rule Library (Next.js / FastAPI / Supabase)
- [ ] Layer 3 — Verification (checklist + OPA + tests)
- [ ] Layer 4 — Validate on a real project
- [ ] Layer 5 — Second pack (EU / GDPR) + public release

## Principles

1. **Cite the version & date** of every regulation referenced.
2. **Never fabricate a control number** — flag uncertain references for verification.
3. **Law and code are separate layers** — never hardcode one country into the engine.
4. **Engineering, not legal advice** — see DISCLAIMER.md.
5. **Lean context** — keep always-loaded files small; load pack detail on demand.
