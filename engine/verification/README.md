# Verification Layer (Layer 3)

> Turns the `[CHECK]` rules from Layer 2 into **automated, blocking checks**.
>
> - Layer 0 = WHAT · Layer 1 = HOW STRICT · Layer 2 = HOW IN CODE · **Layer 3 = PROVE IT.**

A compliance claim is worthless if nothing enforces it. This layer is the “guard” that runs in CI
and fails the build when a rule is violated.

## Two kinds of verification

| Kind | Tool | What it catches | File |
|---|---|---|---|
| **Static code checks** | `checks/run_checks.py` (stdlib only) | banned crypto, secrets in client, missing RLS, missing inventory, PII-in-logs patterns | `checks/run_checks.py` |
| **Policy-as-code** | OPA / Rego | the *project manifest* (`compliance.md` frontmatter / `data-inventory.yaml`) satisfies required controls | `policies/compliance.rego` |

Static checks read the **code**. Policy-as-code reads the **declared facts** about the project and
asserts they meet the pack's requirements. You want both.

## How it runs

1. Locally or in CI, run:
   ```bash
   python3 engine/verification/checks/run_checks.py --target /path/to/your/repo --pack ksa
   ```
2. Exit code `0` = all blocking rules pass. Non-zero = at least one `[MUST]`/`[CHECK]` failed.
3. (Optional) OPA evaluates the manifest:
   ```bash
   opa eval -d engine/verification/policies/compliance.rego -i project/compliance.json 'data.compliance.deny'
   ```
4. Wire both into CI via `ci/compliance-ci.yml` so no non-compliant code merges.

## Mapping to rule IDs

Every check prints the **rule ID** it enforces (e.g. `R-09-8`, `R-05-4`) and the backing control,
so a failure tells you exactly which UCC control + pack section is at risk.

## Boundaries / honesty

- Static checks reduce risk; they don't **guarantee** compliance. A green run means “no *known
  detectable* violation,” not “legally compliant.” Human review + the production-readiness checklist
  (`production-readiness.md`) + legal sign-off still required.
- Pattern checks can have false positives/negatives. Tune `checks/config.yaml` per project.
