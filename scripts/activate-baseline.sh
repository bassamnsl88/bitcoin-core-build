#!/usr/bin/env bash
# تفعيل القاعدة الأساسية: يتحقق من وجود كل ملف مرجعي، ومن صحة YAML،
# ثم يشغّل اختبار سكربت التحقق ببصمة مطابقة وبصمة خاطئة.
# الاستخدام: bash scripts/activate-baseline.sh
set -uo pipefail
cd "$(dirname "$0")/.." || exit 2

fail=0
ok()   { printf '  \033[32m✓\033[0m %s\n' "$1"; }
bad()  { printf '  \033[31m✗\033[0m %s\n' "$1"; fail=$((fail+1)); }
warn() { printf '  \033[33m!\033[0m %s\n' "$1"; }

echo "== 1) الملفات المرجعية =="

required=(
  README.md RUNBOOK.md STATE.md CHECKSUMS.md CONTRIBUTING.md LICENSE .gitignore
  scripts/verify.sh scripts/activate-baseline.sh
  .github/CODEOWNERS .github/PULL_REQUEST_TEMPLATE.md
  .github/workflows/build.yml .github/workflows/report-build-failure.yml
  docs/BASELINE.md docs/OPERATIONS.md docs/ROADMAP.md
  docs/VERIFY.md docs/GOVERNANCE.md docs/CONTINUITY.md docs/AUDIT.md
)

for f in "${required[@]}"; do
  if [ -f "$f" ]; then ok "$f"; else bad "ناقص: $f"; fi
done

echo
echo "== 2) بنية YAML (مفاتيح جذر غير مكررة) =="

for wf in .github/workflows/*.yml; do
  [ -e "$wf" ] || continue
  for key in name on permissions env jobs; do
    n=$(grep -cE "^${key}:" "$wf" 2>/dev/null || echo 0)
    if [ "${n:-0}" -gt 1 ]; then bad "$wf: المفتاح '${key}' مكرر (${n})"; fi
  done
  if python3 -c "import yaml,sys;yaml.safe_load(open(sys.argv[1]))" "$wf" >/dev/null 2>&1; then
    ok "$wf (YAML صالح)"
  else
    warn "$wf (تعذّر التحقق عبر PyYAML)"
  fi
done

echo
echo "== 3) صلاحيات التنفيذ =="

for s in scripts/verify.sh scripts/activate-baseline.sh; do
  if [ -x "$s" ]; then ok "$s قابل للتنفيذ"; else warn "$s غير قابل للتنفيذ — chmod +x $s"; fi
done

echo
echo "== 4) verify.sh --help =="

if sh ./scripts/verify.sh --help >/dev/null 2>&1; then ok "--help يعمل"; else bad "--help فشل"; fi

echo
echo "== 5) اختبار بصمة مطابقة وبصمة خاطئة =="

tmp=$(mktemp -d)
printf 'dummy-binary-content\n' > "$tmp/bitcoind"
printf 'dummy-cli-content\n' > "$tmp/bitcoin-cli"
h1=$(sha256sum "$tmp/bitcoind" | awk '{print $1}')
h2=$(sha256sum "$tmp/bitcoin-cli" | awk '{print $1}')
printf '%s  bitcoind\n%s  bitcoin-cli\n' "$h1" "$h2" > "$tmp/SHA256SUMS.txt"

if sh ./scripts/verify.sh "$tmp" "$tmp/SHA256SUMS.txt" >/dev/null 2>&1; then
  ok "البصمة المطابقة تمرّ"
else
  bad "البصمة المطابقة لم تمرّ"
fi

printf '%064d  bitcoind\n%064d  bitcoin-cli\n' 0 0 > "$tmp/BAD.txt"
if sh ./scripts/verify.sh "$tmp" "$tmp/BAD.txt" >/dev/null 2>&1; then
  bad "البصمة الخاطئة مرّت (يجب أن تفشل)"
else
  ok "البصمة الخاطئة تفشل كما يجب"
fi
rm -rf "$tmp"

echo
if [ "$fail" -eq 0 ]; then
  echo "النتيجة: القاعدة مكتملة — 0 نقائص."
else
  echo "النتيجة: $fail نقائص."
fi
exit $([ "$fail" -eq 0 ] && echo 0 || echo 1)
