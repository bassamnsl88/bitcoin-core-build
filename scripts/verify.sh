#!/bin/sh

set -eu

usage() {
  printf 'Usage: %s <build/bin-directory> <SHA256SUMS-file>\n' "$0"
}

if [ "$#" -eq 1 ] && [ "$1" = "--help" ]; then
  usage
  exit 0
fi

if [ "$#" -ne 2 ]; then
  usage >&2
  exit 2
fi

case "$1" in
  /*) bin_dir=$1 ;;
  *) bin_dir=$PWD/$1 ;;
esac
case "$2" in
  /*) sums_file=$2 ;;
  *) sums_file=$PWD/$2 ;;
esac

if [ ! -d "$bin_dir" ]; then
  printf 'Error: build/bin directory not found: %s\n' "$bin_dir" >&2
  exit 2
fi
if [ ! -f "$sums_file" ]; then
  printf 'Error: checksum file not found: %s\n' "$sums_file" >&2
  exit 2
fi
if ! command -v sha256sum >/dev/null 2>&1; then
  printf 'Error: sha256sum is required\n' >&2
  exit 2
fi

if ! awk '
  $2 == "bitcoind" { bitcoind++ }
  $2 == "bitcoin-cli" { bitcoin_cli++ }
  END { exit !(bitcoind == 1 && bitcoin_cli == 1) }
' "$sums_file"; then
  printf 'Error: checksum file must contain one entry each for bitcoind and bitcoin-cli\n' >&2
  exit 2
fi

cd "$bin_dir"
sha256sum -c "$sums_file"
