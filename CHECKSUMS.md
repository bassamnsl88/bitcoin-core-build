# CHECKSUMS — بصمات الثنائيات المبنيّة

سجل مرجعي لبصمات SHA-256 لكل بناء موثّق. تُنسخ هنا من مخرجات `sha256sum` الحقيقية فقط.

## كيفية التسجيل

```bash
cd build/bin
sha256sum bitcoind bitcoin-cli bitcoin-qt 2>/dev/null | tee ../../CHECKSUMS.tmp
cd ../..
{
  echo ""
  echo "### vX.Y.Z — $(uname -srm)"
  echo '```'
  cat CHECKSUMS.tmp
  echo '```'
} >> CHECKSUMS.md
rm CHECKSUMS.tmp
```

## التحقق من بصمة

```bash
sha256sum -c <(echo "PASTE_HASH  bitcoind")
```

## السجل

| الإصدار | النظام | التاريخ | bitcoind | bitcoin-cli |
|---|---|---|---|---|
| v29.0 | ubuntu-latest (GitHub Actions) | 2026-12-13 | `9101891ae80fc71fae17f89352ace0d23e9281ad0d81200b19c62f1222ca1eb1` | `465c8107a7bffda7ff1bf0b8889b30c232542bd25cebc60702288f3b99240050` |

### تفصيل أول بناء موثّق — v29.0

- المصدر: وسم `v29.0`، commit `f490f5562d4b20857ef8d042c050763795fd43da`.
- التشغيل: https://github.com/bassamnsl88/bitcoin-core-build/actions/runs/49055751989
  (build-and-verify #8، `conclusion: success`، مدة 11m 20s، كل الخطوات ناجحة).
- الـcommit المبني: `c37025742dac1abb2824cfe3d97440a9570efcb2`.
- الأثر: `checksums-v29.0` (265 بايت)،
  https://github.com/bassamnsl88/bitcoin-core-build/actions/runs/49055751989/artifacts/16651902138
  بصمة الأثر: `sha256:8f67c627deda73ce19aa1159b1ee8e868d9df77a00148e2a6b4f1dccbb207fcc`.
- المحتوى المسجّل أعلاه منسوخ من أثر `SHA256SUMS` لذلك التشغيل كما ظهر في ملخصه، ولم يُختلق.

```
9101891ae80fc71fae17f89352ace0d23e9281ad0d81200b19c62f1222ca1eb1  bitcoind
465c8107a7bffda7ff1bf0b8889b30c232542bd25cebc60702288f3b99240050  bitcoin-cli
```

### تحقق آلي

`python3 scripts/audit_baseline.py` يتحقق من وجود كل ملفات القاعدة، من صحة ملفّي
الـworkflow، من أن منطق البصمات يرفض الخطأ، ومن تسجيل البصمات أعلاه.

> للمقارنة: Bitcoin Core ينشر `SHA256SUMS` للإصدار في `bitcoincore.org/bin/bitcoin-core-X.Y.Z/`.
