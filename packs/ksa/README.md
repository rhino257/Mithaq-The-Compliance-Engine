# KSA Regulation Pack (Layer 1)

First reference implementation. Crosswalks Saudi frameworks onto the Universal Control Core (`engine/universal-control-core.md`).

## ⚠️ Applicability — read first

Not every Saudi framework is mandatory for every project. For a **private-sector** product (e.g. an OCR SaaS) that processes personal data of people in KSA:

| Framework | Mandatory for this project? | Why |
|---|---|---|
| **PDPL** + Implementing Regs + Transfer Reg | ✅ **Yes** | SDAIA enforces it on all private-sector personal-data processing |
| **ECC-2:2024** | ⚪ Best-practice baseline | NCA frameworks are *mandatory* for government + CNI entities; *strongly encouraged* for others. Use it as the security "how" behind PDPL Art.19 |
| **DCC-1:2022** | ⚪ Best-practice baseline | Same as ECC. Classification-driven data controls |
| **NCS-1:2020** | ⚪ Adopt via ECC/DCC | The cryptographic baseline referenced by all NCA frameworks |
| **CCC-2:2024** | ⚪ Best-practice (CST role) | Mandatory only for government/CNI cloud use. You consume cloud (Supabase/Gemini) → apply the **CST (Tenant)** controls voluntarily |

> Bottom line: **PDPL is your legal obligation.** ECC/DCC/NCS/CCC are the engineering standard you adopt to *prove* PDPL Art.19 "appropriate technical measures" and to be enterprise/government-ready.

## Files in this pack

| File | Maps |
|---|---|
| `PDPL.md` | Privacy law → UCC (the mandatory layer) |
| `ECC-2-2024.md` | Essential Cybersecurity Controls → UCC |
| `DCC-1-2022.md` | Data Cybersecurity Controls (classification-driven) → UCC |
| `NCS-1-2020.md` | National Cryptographic Standards → UCC-09 (the richest code-rule source) |
| `CCC-2-2024.md` | Cloud Cybersecurity Controls (Tenant role) → UCC |
| `sources/` | The original framework texts (do not edit) |

## Status
- [x] PDPL crosswalk
- [x] ECC-2:2024 crosswalk
- [x] DCC-1:2022 crosswalk
- [x] NCS-1:2020 crosswalk
- [x] CCC-2:2024 crosswalk (Tenant role)

## KSA-specific controls (no universal-core home — pack-only)
These have no UCC equivalent and apply only in KSA:
- Saudization of cybersecurity positions (ECC-2:2024 §1-2-2)
- Managed SOC with remote access must be physically located in KSA (ECC-2:2024 §4-1-3-2)
- Saudi-national-only data access for Secret/Top Secret (DCC-1:2022 §2-1-1-1)
- Data localization → governed by **NDMO**, not ECC/CCC (both removed their localization controls; obligation moved, not deleted)
- Email SPF+DKIM+DMARC all three required (ECC-2:2024 §2-4-3-5)

> Principle: every reference below cites a version + exact §. Items the source itself flagged uncertain are tagged `VERIFY`.
