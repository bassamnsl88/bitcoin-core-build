# bitcoin-core-build

> نسخة مرجعية للتصنيع (reference build recipe) — المالك: bassamnsl88.
> الأوامر من ملفَي Bitcoin Core الرسميين: `doc/build-unix.md` و`doc/README.md`.

## 1) التبعيات (Ubuntu/Debian)

```bash
sudo apt update
sudo apt install -y build-essential cmake python3 libboost-dev \
  libsqlite3-dev libcapnp-dev capnproto libzmq3-dev pkgconf \
  qt6-base-dev qt6-tools-dev qt6-l10n-tools qt6-tools-dev-tools \
  libgl-dev qt6-wayland libqrencode-dev
```

## 2) المصدر والبناء

```bash
git clone https://github.com/bitcoin/bitcoin.git
cd bitcoin
cmake -B build -DBUILD_GUI=ON -DWITH_ZMQ=ON -DENABLE_IPC=ON
cmake --build build -j$(nproc)
ctest --test-dir build -j$(nproc)
```

بديل بلا محفظة/Qt (P2P فقط):

```bash
cmake -B build -DENABLE_WALLET=OFF
```

## 3) التشغيل

```bash
./build/bin/bitcoind -daemon
./build/bin/bitcoin-cli getblockchaininfo
./build/bin/bitcoin-qt
./build/bin/bitcoin help
```

تنبيه: التشغيل الكامل ينزّل البلوكشين (مئات الجيجابايت) وقد يستغرق ساعات إلى أيام.

## 4) الثنائيات الجاهزة

بدل البناء: https://bitcoincore.org/en/download/ ثم فك الضغط وتشغيل `bin/bitcoind`.

## الرخصة

هذا الملف توثيقي؛ Bitcoin Core نفسه تحت رخصة MIT.

## Quick verification

تحقق من بصمات `bitcoind` و`bitcoin-cli` وأعد البناء من وسم مثبّت عبر
[دليل التحقق](docs/VERIFY.md). يمكن مقارنة البصمات محليًا باستخدام
[`scripts/verify.sh`](scripts/verify.sh).
