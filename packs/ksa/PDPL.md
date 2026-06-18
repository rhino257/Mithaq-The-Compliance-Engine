---
pack: KSA
framework: PDPL
full_name: Personal Data Protection Law
issuer: Royal Decree M/19 (2021), amended M/148 (2023); regulator SDAIA
status: in force (full enforcement 14 Sep 2024)
mandatory_for: all private-sector processing of personal data of people in KSA
language_note: Arabic binding; English reference only
---

# PDPL → Universal Control Core crosswalk

This is the **mandatory** layer for a KSA personal-data product. Maps PDPL articles to UCC families.

| UCC | PDPL reference | Relationship | Code-rule implications |
|---|---|---|---|
| UCC-01 Data inventory & classification | Art.31 (Records of Processing); Art.1(11) sensitive-data definition | exact | Maintain RoPA with all Art.31 fields; flag sensitive categories (health, biometric, genetic, credit, religious, criminal). Sensitive scope is **broader** than GDPR Art.9 |
| UCC-02 Roles & accountability | Art.30(2) DPO; Art.8 controller stays responsible | exact | Appoint DPO where thresholds met (`VERIFY` IR thresholds); record accountability |
| UCC-03 Risk / DPIA | Art.22 (impact assessment) | exact | DPIA for high-risk processing (sensitive data, large-scale, systematic monitoring) before launch |
| UCC-05 Authorization & least privilege | Art.23 (health data — minimum-access) | subset | Restrict sensitive-data access to the minimum personnel necessary |
| UCC-07/08/09 Encryption | Art.19 (security measures, **including during transfer**) | subset | "All necessary organisational/administrative/technical measures"; encryption is the expected technical measure. Backed by NCS-1:2020 |
| UCC-10 Data minimization & retention | Art.11(3) minimization; Art.11(4)+Art.18 destruction; Art.14 quality | exact | Collect minimum; destroy when purpose ceases; mandatory retention exceptions Art.18(2)(a)(b). **Anonymize, not pseudonymize**, to retain |
| UCC-11 Lawful basis & consent | Art.5–7 bases; Art.12 privacy policy; Art.13 notice at collection | stricter | Consent cannot be a condition of service (Art.7); no legitimate-interest basis for sensitive data; granular consent logged with timestamp + version |
| UCC-12 Data-subject rights | Art.4 (informed/access/portability/correction/destruction); Art.5(2) withdraw consent; Art.21 response | exact | Implement access, export (readable format), correction, deletion, consent-withdrawal flows; track SLA (~30 days, `VERIFY` IR) |
| UCC-13 Cross-border transfer | Art.29 + Personal Data Transfer Regulation (Sep 2024) | stricter | Lawful purpose + adequacy/SCCs/BCRs + minimization + TIA. Use **SDAIA-approved** SCCs, NOT GDPR SCCs. Data residency config + transfer logging |
| UCC-14 Logging & audit trail | Art.31 (records); Art.20 (breach awareness) | partial | Keep processing records; audit trail to evidence breach-awareness timing |
| UCC-16 Incident & breach notification | Art.20 | exact | Notify SDAIA on becoming aware (72h where harmful, `VERIFY` IR); notify data subject without undue delay for high-risk. Clock starts at **awareness**, not investigation-complete |
| UCC-18 Third-party / vendor | Art.8 (processor governance, incl. sub-processors) | exact | Written DPA with every processor; monitor compliance; sub-processor clauses |

## KSA-specific (pack-only) controls
| ID | Requirement | PDPL ref |
|---|---|---|
| KSA-PDPL-01 | Marketing only with prior consent + clear opt-out; **no sensitive data** for marketing | Art.25, 26 |
| KSA-PDPL-02 | No copying of identifiable official documents except where legally required | Art.28 |
| KSA-PDPL-03 | Credit-data explicit-consent verification + disclosure notification | Art.24 |
| KSA-PDPL-04 | Confidentiality obligation survives end of employment/contract | Art.41 |
| KSA-PDPL-05 | Public-sector entities report to **NDMO**, not SDAIA | Art.30 |

## VERIFY against Implementing Regulations / Transfer Regulation
- Exact DPO designation thresholds; data-subject response timeline; sensitive-data consent conditions; anonymisation standard satisfying Art.18; adequate-jurisdictions list; approved SCC text; TIA methodology.
