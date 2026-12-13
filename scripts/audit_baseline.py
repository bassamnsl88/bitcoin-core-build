#!/usr/bin/env python3
"""فحص القاعدة الأساسية بلا shell: وجود الملفات، بنية YAML، وسلامة منطق
البصمات (SHA-256). يعمل على الجهاز مباشرة.

Run: python scripts/audit_baseline.py
"""
import hashlib
import os
import re
import sys

REQUIRED = [
    "README.md", "RUNBOOK.md", "STATE.md", "CHECKSUMS.md", "CONTRIBUTING.md",
    "LICENSE", ".gitignore", "scripts/verify.sh", "scripts/activate-baseline.sh",
    ".github/CODEOWNERS", ".github/PULL_REQUEST_TEMPLATE.md",
    ".github/workflows/build.yml", ".github/workflows/report-build-failure.yml",
    "docs/BASELINE.md", "docs/OPERATIONS.md", "docs/ROADMAP.md",
    "docs/VERIFY.md", "docs/GOVERNANCE.md", "docs/CONTINUITY.md",
    "docs/AUDIT.md", "docs/BRANCH-PROTECTION.md",
]
ROOT_KEYS = ["name", "on", "permissions", "env", "jobs"]
problems = []


def ok(m):
    print(f"  ok   {m}")


def bad(m):
    print(f"  FAIL {m}")
    problems.append(m)


print("== 1) الملفات المرجعية ==")
for f in REQUIRED:
    if os.path.isfile(f):
        ok(f"{f} ({os.path.getsize(f)} B)")
    else:
        bad(f"ناقص: {f}")

print("\n== 2) بنية YAML ورؤوس الـworkflows ==")
try:
    import yaml
    have_yaml = True
except ImportError:
    have_yaml = False
    print("  ! PyYAML غير متاح — فحص نصي فقط")

wf_dir = ".github/workflows"
for wf in sorted(os.listdir(wf_dir)) if os.path.isdir(wf_dir) else []:
    if not wf.endswith((".yml", ".yaml")):
        continue
    path = os.path.join(wf_dir, wf)
    text = open(path, encoding="utf-8").read()
    for key in ROOT_KEYS:
        n = len(re.findall(rf"^{key}:", text, re.M))
        if n > 1:
            bad(f"{path}: المفتاح '{key}' مكرر {n} مرة")
    if have_yaml:
        try:
            data = yaml.safe_load(text) or {}
            jobs = data.get("jobs", {})
            perms = data.get("permissions", "غير محددة")
            ok(f"{path}: صالح، {len(jobs)} job، permissions={perms}")
        except Exception as e:
            bad(f"{path}: YAML غير صالح — {e}")
    else:
        ok(f"{path} (فحص نصي)")

print("\n== 3) منطق التحقق من البصمات (محاكاة verify.sh) ==")


def parse_sums(path):
    entries = []
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if not line:
            continue
        parts = line.split()
        if len(parts) < 2:
            continue
        entries.append((parts[0].lower(), parts[1].lstrip("*")))
    return entries


def verify(bin_dir, sums_file):
    entries = parse_sums(sums_file)
    if sorted(n for _, n in entries) != ["bitcoin-cli", "bitcoind"]:
        return False, "الملف يجب أن يحتوي bitcoind و bitcoin-cli مرة واحدة لكل منهما"
    for digest, name in entries:
        target = os.path.join(bin_dir, name)
        if not os.path.isfile(target):
            return False, f"الثنائي غير موجود: {name}"
        actual = hashlib.sha256(open(target, "rb").read()).hexdigest()
        if actual != digest:
            return False, f"عدم تطابق لـ {name}"
    return True, "مطابق"


import tempfile

with tempfile.TemporaryDirectory() as tmp:
    payload = {"bitcoind": b"dummy-binary-content\n", "bitcoin-cli": b"dummy-cli-content\n"}
    for name, data in payload.items():
        open(os.path.join(tmp, name), "wb").write(data)

    good = os.path.join(tmp, "SHA256SUMS.txt")
    with open(good, "w") as fh:
        for name, data in payload.items():
            fh.write(f"{hashlib.sha256(data).hexdigest()}  {name}\n")
    passed, why = verify(tmp, good)
    ok(f"بصمة مطابقة: {why}") if passed else bad(f"بصمة مطابقة فشلت: {why}")

    wrong = os.path.join(tmp, "BAD.txt")
    with open(wrong, "w") as fh:
        fh.write("0" * 64 + "  bitcoind\n" + "0" * 64 + "  bitcoin-cli\n")
    passed, why = verify(tmp, wrong)
    if passed:
        bad("البصمة الخاطئة مرّت — خطر")
    else:
        ok(f"بصمة خاطئة مرفوضة: {why}")

    only_one = os.path.join(tmp, "ONE.txt")
    with open(only_one, "w") as fh:
        fh.write(hashlib.sha256(payload["bitcoind"]).hexdigest() + "  bitcoind\n")
    passed, why = verify(tmp, only_one)
    if passed:
        bad("ملف ناقص الثنائي الثاني مرّ")
    else:
        ok(f"ملف ناقص مرفوض: {why}")

print("\n== 4) CHECKSUMS.md مقابل بصمات التشغيل الناجح الحقيقية ==")
markdown = open("CHECKSUMS.md", encoding="utf-8").read()
real = {
    "bitcoind": "9101891ae80fc71fae17f89352ace0d23e9281ad0d81200b19c62f1222ca1eb1",
    "bitcoin-cli": "465c8107a7bffda7ff1bf0b8889b30c232542bd25cebc60702288f3b99240050",
}
for name, h in real.items():
    if h in markdown:
        ok(f"{name} مسجّل: {h[:16]}…")
    else:
        bad(f"{name} غير مسجّل في CHECKSUMS.md")

print("\n== 5) لا أسرار في الملفات المتتبعة ==")
secret_patterns = [
    (r"ghp_[A-Za-z0-9]{20,}", "GitHub token"),
    (r"github_pat_[A-Za-z0-9_]{20,}", "GitHub PAT"),
    (r"-----BEGIN [A-Z ]*PRIVATE KEY-----", "private key"),
    (r"AKIA[0-9A-Z]{16}", "AWS key"),
]
leaks = 0
for root, dirs, files in os.walk("."):
    dirs[:] = [d for d in dirs if d != ".git"]
    for name in files:
        path = os.path.join(root, name)
        try:
            text = open(path, encoding="utf-8").read()
        except (UnicodeDecodeError, OSError):
            continue
        for pattern, label in secret_patterns:
            if re.search(pattern, text):
                bad(f"{path}: يشتبه بـ {label}")
                leaks += 1
if not leaks:
    ok("لا مفاتيح أو أسرار")

print()
if problems:
    print(f"النتيجة: {len(problems)} نقص")
    sys.exit(1)
print("النتيجة: القاعدة مكتملة — 0 نقائص.")
