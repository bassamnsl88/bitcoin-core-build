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
| v29.0 | — | — | لم يُسجَّل بعد | لم يُسجَّل بعد |

> للمقارنة: Bitcoin Core ينشر `SHA256SUMS` للإصدار في `bitcoincore.org/bin/bitcoin-core-X.Y.Z/`.
