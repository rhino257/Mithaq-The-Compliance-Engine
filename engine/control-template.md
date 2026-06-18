---
id: UCC-08
title: Encryption at Rest
domain: Data Protection
severity: high            # low | medium | high | critical
applies_when:            # the engine includes this control only if any condition is true
  - stores_personal_data
  - stores_sensitive_data
maps_to:                 # crosswalk to specific regulations (filled by packs)
  - framework: KSA-NCS-1:2020
    ref: "§ (VERIFY)"
    relationship: stricter
  - framework: EU-GDPR
    ref: "Art.32"
    relationship: subset
status: draft            # draft | reviewed | verified
---

# Encryption at Rest

## Intent
Personal and sensitive data must be encrypted when stored, so that a stolen disk, backup, or database dump does not expose readable data.

## Why it matters
Most regulators treat "appropriate technical measures" as including encryption at rest for personal data. Absence is a common audit failure and increases breach-notification exposure.

## Code rules (translate per stack)
- Database encryption at rest is enabled.
- Highly sensitive columns/files are encrypted at the application layer in addition to disk encryption.
- Encryption keys are managed per the cryptographic-standards control (UCC-09): stored in a secret manager, rotated, never in source.

## Verification
- [ ] Storage provider reports encryption-at-rest enabled.
- [ ] Sensitive columns identified and encrypted.
- [ ] Key storage + rotation documented.

## References
- Universal Control Core: UCC-08
- (Packs add exact regulation references here, with version + date.)
