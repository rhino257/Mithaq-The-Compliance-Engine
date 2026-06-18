# Compliance Engine — Layer 3 policy-as-code (Open Policy Agent / Rego)
#
# Evaluates a PROJECT MANIFEST (declared facts) against the pack's required controls.
# Static code checks read the code; this reads what the project *claims* and asserts
# the claims are complete and consistent.
#
# Run:
#   opa eval -d compliance.rego -i project/compliance.json 'data.compliance.deny'
# A non-empty `deny` set = non-compliant.
#
# Expected input shape (project/compliance.json), produced from the Layer-4 manifest:
# {
#   "pack": "ksa",
#   "crypto_level": "advanced",
#   "tables": [
#     {"name": "ocr_pages", "pii": true, "rls": true, "classification": "confidential",
#      "lawful_basis": "contract", "retention_days": 365}
#   ],
#   "data_subject_rights": ["access","correction","deletion","withdraw_consent"],
#   "breach_notification": {"authority": "SDAIA", "hours": 72},
#   "vendors": [{"name":"gemini","region":"us","data_shared":"ocr_text","cross_border":true,"transfer_basis":""}],
#   "logs": {"retention_months": 12, "pii_in_logs": false}
# }

package compliance

import future.keywords.in
import future.keywords.if

default allow := false
allow if count(deny) == 0

# UCC-05 / R-05-1: every PII table must have RLS
deny[msg] if {
	some t in input.tables
	t.pii == true
	not t.rls
	msg := sprintf("UCC-05 (R-05-1): table '%s' holds PII but RLS is disabled", [t.name])
}

# UCC-11 / R-11-1: every PII table needs a lawful basis
deny[msg] if {
	some t in input.tables
	t.pii == true
	not t.lawful_basis
	msg := sprintf("UCC-11 (R-11-1): table '%s' has no lawful_basis (PDPL Art.5)", [t.name])
}

# UCC-10 / R-10-2: every PII table needs a retention period
deny[msg] if {
	some t in input.tables
	t.pii == true
	not t.retention_days
	msg := sprintf("UCC-10 (R-10-2): table '%s' has no retention_days (PDPL Art.18)", [t.name])
}

# UCC-12 / R-12-1: required data-subject rights must all be implemented
required_rights := {"access", "correction", "deletion", "withdraw_consent"}
deny[msg] if {
	some r in required_rights
	not r in {x | some x in input.data_subject_rights}
	msg := sprintf("UCC-12 (R-12-1): data-subject right '%s' not implemented (PDPL Art.4)", [r])
}

# UCC-13 / R-13-1: cross-border vendor must declare a transfer basis
deny[msg] if {
	some v in input.vendors
	v.cross_border == true
	v.transfer_basis == ""
	msg := sprintf("UCC-13 (R-13-1): vendor '%s' is cross-border but has no transfer_basis (PDPL Art.29)", [v.name])
}

# UCC-14 / R-14-1: PII must not be in logs
deny[msg] if {
	input.logs.pii_in_logs == true
	msg := "UCC-14 (R-14-1): pii_in_logs is true — PII must never be logged"
}

# UCC-14 / R-14-3: logs retained >= 12 months (ECC-2:2024 2-12-3-5)
deny[msg] if {
	input.logs.retention_months < 12
	msg := sprintf("UCC-14 (R-14-3): log retention %d months < 12 (ECC-2:2024 2-12-3-5)", [input.logs.retention_months])
}

# UCC-16 / R-16-2: breach notification authority + 72h must be declared
deny[msg] if {
	not input.breach_notification.authority
	msg := "UCC-16 (R-16-2): no breach-notification authority declared (PDPL Art.20 → SDAIA)"
}
deny[msg] if {
	input.breach_notification.hours > 72
	msg := sprintf("UCC-16 (R-16-2): breach notification %dh > 72h (PDPL Art.20)", [input.breach_notification.hours])
}

# UCC-09 / R-09-1: ADVANCED crypto level required when any table is secret+
deny[msg] if {
	some t in input.tables
	t.classification in {"secret", "top_secret"}
	input.crypto_level != "advanced"
	msg := sprintf("UCC-09 (R-09-1): table '%s' is %s but crypto_level is not 'advanced' (NCS-1:2020)", [t.name, t.classification])
}
