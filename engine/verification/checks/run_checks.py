#!/usr/bin/env python3
"""
Compliance Engine — Layer 3 static checks (stdlib only).

Scans a target repository for detectable violations of the Layer-2 code rules
and prints a report mapped to rule IDs (R-<UCC>-<n>) and backing controls.

Usage:
    python3 run_checks.py --target /path/to/repo [--pack ksa] [--strict]

Exit code 0 = no blocking violations. Non-zero = at least one blocking failure.

This is a *risk-reduction* tool, not proof of legal compliance. False positives
are possible; tune via a config.yaml next to this script (optional).
"""
import argparse
import os
import re
import sys
import json

# ----------------------------------------------------------------------------
# Rule definitions. Each rule scans files and reports matches.
# severity: "block" (fails build) or "warn".
# ----------------------------------------------------------------------------

CODE_EXT = (".py", ".js", ".jsx", ".ts", ".tsx", ".sql", ".go", ".rb", ".java", ".php")
FRONTEND_HINT = ("app/", "src/", "components/", "pages/", "public/", "client")
SKIP_DIRS = {".git", "node_modules", ".next", "dist", "build", "venv", ".venv",
             "__pycache__", "sources", ".turbo", "coverage"}

# Banned cryptographic primitives — R-09-8 / UCC-09 / NCS-1:2020
BANNED_CRYPTO = [
    (r"\bMD5\b|hashlib\.md5|createHash\(['\"]md5", "MD5 hash"),
    (r"\bSHA1\b|hashlib\.sha1|createHash\(['\"]sha1", "SHA-1 hash"),
    (r"hashlib\.sha256|createHash\(['\"]sha256", "plain SHA-256 (not accepted by NCS; use SHA-384+/SHA-3)"),
    (r"\bECB\b|MODE_ECB", "ECB mode (forbidden)"),
    (r"Math\.random\(", "Math.random() for crypto (use crypto.randomBytes)"),
    (r"\brandom\.random\(|\brandom\.randint\(", "random module for crypto (use secrets/os.urandom)"),
    (r"\bDES\b|\b3DES\b|\bRC4\b", "weak cipher (DES/3DES/RC4)"),
    (r"\bTLSv1\b|\bTLSv1\.1\b|PROTOCOL_TLSv1\b", "TLS < 1.2 (forbidden)"),
]

# Secrets that must never reach the client — R-05-4 / R-06-2 / UCC-05/06
CLIENT_SECRET_PATTERNS = [
    (r"service_role", "Supabase service_role key in client-exposed code"),
    (r"NEXT_PUBLIC_[A-Z_]*(SECRET|KEY|TOKEN|PASSWORD)", "secret exposed via NEXT_PUBLIC_* (ships to browser)"),
]

# Hardcoded secret heuristics — R-06-1 / UCC-06
HARDCODED_SECRET = [
    (r"(?i)(api[_-]?key|secret|password|token)\s*[:=]\s*['\"][A-Za-z0-9_\-]{16,}['\"]",
     "possible hardcoded secret"),
    (r"AIza[0-9A-Za-z\-_]{20,}", "possible Google/Gemini API key literal"),
]

# PII in logs heuristic — R-14-1 / UCC-14
PII_LOG = [
    (r"(?i)(logger?|console|print)\s*[\.(].{0,40}(document_text|raw_text|ocr_text|extracted|full_name|national_id|iban|card_number)",
     "possible PII written to logs"),
]


def iter_files(target):
    for root, dirs, files in os.walk(target):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for f in files:
            yield os.path.join(root, f)


def scan_patterns(target, patterns, exts=CODE_EXT, frontend_only=False):
    hits = []
    for path in iter_files(target):
        if exts and not path.endswith(exts):
            continue
        rel = os.path.relpath(path, target)
        if frontend_only and not any(h in rel.replace(os.sep, "/") for h in FRONTEND_HINT):
            continue
        try:
            with open(path, "r", encoding="utf-8", errors="ignore") as fh:
                for i, line in enumerate(fh, 1):
                    for rx, desc in patterns:
                        if re.search(rx, line):
                            hits.append((rel, i, desc, line.strip()[:120]))
        except (OSError, UnicodeError):
            continue
    return hits


def check_rls(target):
    """R-05-1 / UCC-05: every CREATE TABLE in *.sql should have ENABLE ROW LEVEL SECURITY."""
    created, rls_enabled = set(), set()
    for path in iter_files(target):
        if not path.endswith(".sql"):
            continue
        try:
            text = open(path, encoding="utf-8", errors="ignore").read()
        except OSError:
            continue
        for m in re.finditer(r"create\s+table\s+(?:if\s+not\s+exists\s+)?[\"`]?(\w+)", text, re.I):
            created.add(m.group(1).lower())
        for m in re.finditer(r"alter\s+table\s+[\"`]?(\w+)[\"`]?\s+enable\s+row\s+level", text, re.I):
            rls_enabled.add(m.group(1).lower())
    missing = sorted(created - rls_enabled)
    return created, missing


def check_file_exists(target, names):
    found = {}
    for name in names:
        found[name] = os.path.exists(os.path.join(target, name))
    return found


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--target", required=True, help="Path to the repo to scan")
    ap.add_argument("--pack", default="ksa")
    ap.add_argument("--strict", action="store_true", help="Treat warnings as blocking too")
    ap.add_argument("--json", action="store_true", help="Emit JSON report")
    args = ap.parse_args()

    target = os.path.abspath(args.target)
    if not os.path.isdir(target):
        print(f"ERROR: target not found: {target}")
        return 2

    report = []  # (rule_id, control, severity, status, detail)

    def add(rule_id, control, severity, hits, label):
        if hits:
            for h in hits:
                if isinstance(h, tuple) and len(h) == 4:
                    detail = f"{h[0]}:{h[1]} — {h[2]} → {h[3]}"
                else:
                    detail = str(h)
                report.append((rule_id, control, severity, "FAIL", detail))
        else:
            report.append((rule_id, control, severity, "PASS", label))

    # R-09-8 banned crypto
    add("R-09-8", "UCC-09 / NCS-1:2020", "block",
        scan_patterns(target, BANNED_CRYPTO), "no banned crypto primitives found")
    # R-05-4 / R-06-2 client secrets
    add("R-05-4", "UCC-05/06", "block",
        scan_patterns(target, CLIENT_SECRET_PATTERNS, frontend_only=True), "no client-exposed secrets")
    # R-06-1 hardcoded secrets
    add("R-06-1", "UCC-06", "block",
        scan_patterns(target, HARDCODED_SECRET), "no obvious hardcoded secrets")
    # R-14-1 PII in logs
    add("R-14-1", "UCC-14", "warn",
        scan_patterns(target, PII_LOG), "no obvious PII-in-logs patterns")

    # R-05-1 RLS coverage
    created, missing_rls = check_rls(target)
    if created:
        add("R-05-1", "UCC-05 / ECC-2:2024 2-2-3-3", "block",
            [f"table '{t}' has no ENABLE ROW LEVEL SECURITY" for t in missing_rls],
            f"RLS enabled on all {len(created)} detected table(s)")
    else:
        report.append(("R-05-1", "UCC-05", "warn", "SKIP", "no CREATE TABLE statements found to check"))

    # R-01-3 / R-18-1 required governance files
    files = check_file_exists(target, ["data-inventory.yaml", "vendors.yaml"])
    for name, exists in files.items():
        rid = "R-01-3" if name == "data-inventory.yaml" else "R-18-1"
        ctrl = "UCC-01" if name == "data-inventory.yaml" else "UCC-18"
        report.append((rid, ctrl, "warn", "PASS" if exists else "FAIL",
                       f"{name} present" if exists else f"{name} missing"))

    # ---- output ----
    if args.json:
        print(json.dumps([dict(rule=r, control=c, severity=s, status=st, detail=d)
                          for r, c, s, st, d in report], ensure_ascii=False, indent=2))
    else:
        print(f"\nCompliance static checks — pack={args.pack} target={target}\n" + "=" * 70)
        for rule_id, control, sev, status, detail in report:
            icon = {"PASS": "✓", "FAIL": "✗", "SKIP": "–"}[status]
            print(f"[{icon}] {status:4} {rule_id:8} ({sev:5}) {control}\n        {detail}")
        print("=" * 70)

    fails = [r for r in report if r[3] == "FAIL"]
    blocking = [r for r in fails if r[2] == "block" or args.strict]
    print(f"\nSummary: {len([r for r in report if r[3]=='PASS'])} pass, "
          f"{len(fails)} fail ({len(blocking)} blocking).")
    return 1 if blocking else 0


if __name__ == "__main__":
    sys.exit(main())
