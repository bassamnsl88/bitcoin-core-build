# RUNBOOK — نسخة مرجعية للتصنيع

الغاية: كل بناء يخرج بنفس النتيجة، ومُثبت بالشيفرات. المالك: @bassamnsl88.

## 0) نقاط التفتيش (Checkpoints)

| # | التفتيش | معيار القبول |
|---|---|---|
| CP1 | التبعيات | `apt` نجح و`cmake --version` ≥ 3.22 |
| CP2 | الإصدار مثبّت | `git checkout v29.0` (وسم إصدار، لا main) |
| CP3 | البناء | `cmake --build` بلا أخطاء |
| CP4 | الاختبار | `ctest` نسبة النجاح 100% |
| CP5 | السجلّات | `SHA256SUMS` للثنائيات في `CHECKSUMS.md` |

## 1) الإصدار المثبّت

```bash
git clone https://github.com/bitcoin/bitcoin.git
cd bitcoin
git fetch --tags
git checkout v29.0          # راجع الوسوم: git tag --sort=-v:refname | head
git describe --tags --always # يجب أن يطبع v29.0
```

قاعدة: لا بناء من `main` لأغراض المرجعية؛ `main` للتجربة فقط.

## 2) البناء والاختبار

```bash
cmake -B build -DBUILD_GUI=ON -DWITH_ZMQ=ON -DENABLE_IPC=ON
cmake --build build -j"$(nproc)"
ctest --test-dir build -j"$(nproc)" --output-on-failure
```

## 3) بصمة الثنائيات

```bash
cd build/bin && sha256sum bitcoind bitcoin-cli bitcoin-qt 2>/dev/null
```

تسجَّل في `CHECKSUMS.md` مع تاريخ واسم النظام.

## 4) تشغيل عقدة مكتبية (regtest) للتجربة بلا بلوكشين حقيقي

```bash
./build/bin/bitcoind -regtest -daemon -datadir=/tmp/btc-regtest
./build/bin/bitcoin-cli -regtest -datadir=/tmp/btc-regtest createwallet test
./build/bin/bitcoin-cli -regtest -datadir=/tmp/btc-regtest getnewaddress
./build/bin/bitcoin-cli -regtest -datadir=/tmp/btc-regtest stop
```

CJDNS/I2P/Tor: اختيارية، انظر `doc/tor.md` و`doc/i2p.md`.

## 5) قواعد أمنية

- لا تضع `rpcuser/rpcpassword` في `bitcoin.conf`؛ استخدم `rpcauth` أو ملف كوكي.
- المستخدم `bitcoin` غير جذري، `datadir` بصلاحيات 700.
- واجهة RPC لا تُعرض على الإنترنت؛ منفذ 8332 محلي فقط.
- انشر بصمات SHA256 لأي ثنائي توزّعه.

## 6) التراخيص والنسب

Bitcoin Core تحت MIT — احتفظ بـ`COPYING` ولا تلمّح لارتباط رسمي في الاسم/الشعار.
