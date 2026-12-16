#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
BIN_DIR="$SCRIPT_DIR/bin"
SRC_DIR="$SCRIPT_DIR/src"
DATA_DIR="$SCRIPT_DIR/data"
CONF_FILE="$SRC_DIR/bitcoin.conf"

mkdir -p "$DATA_DIR/blocks" "$DATA_DIR/chainstate" "$DATA_DIR/wallets"

if [ ! -f "$CONF_FILE" ]; then
  echo "ملف الإعدادات غير موجود في المسار: $CONF_FILE" >&2
  exit 1
fi

BITCOIND="$BIN_DIR/bitcoind"
if [ ! -x "$BITCOIND" ]; then
  if command -v bitcoind >/dev/null 2>&1; then
    BITCOIND="$(command -v bitcoind)"
  else
    echo "لم يتم العثور على bitcoind في '$BIN_DIR' ولا ضمن PATH." >&2
    exit 1
  fi
fi

echo "تشغيل bitcoind..."
echo "  المسار التنفيذي : $BITCOIND"
echo "  ملف التكوين    : $CONF_FILE"
echo "  مجلد البيانات  : $DATA_DIR"

exec "$BITCOIND" -conf="$CONF_FILE" -datadir="$DATA_DIR"
