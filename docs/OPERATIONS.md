# OPERATIONS — تشغيل العقدة والمحفظة بأمان

مصدر الأوامر: `doc/managing-wallets.md` و`doc/JSON-RPC-interface.md` و`doc/init.md` من مستودع Bitcoin Core.

## 1) حساب مستخدم غير جذري ومسارات

```bash
sudo useradd -r -m -d /home/bitcoin -s /bin/bash bitcoin
sudo -iu bitcoin mkdir -p ~/.bitcoin
chmod 700 /home/bitcoin/.bitcoin
```

## 2) مصادقة RPC — بدون كلمات مرور نصّية

طريقة الكوكي (الافتراضية، الأفضل محليًا):

```bash
# الكوكي يُنشأ تلقائيًا عند التشغيل
cat ~/.bitcoin/.cookie | cut -d: -f2   # لا تطبعه في السجلات أو الشات
bitcoin-cli --datadir=$HOME/.bitcoin getblockchaininfo
```

طريقة `rpcauth` (للاتصال عن بعد عبر نفق فقط):

```bash
python3 rpcauth.py nodeuser            # من مستودع bitcoin/share/rpcauth/rpcauth.py
# يخرج: rpcauth=nodeuser:سالت:هاش — يوضع في bitcoin.conf
```

قواعد: لا `rpcuser`، لا `rpcpassword`، لا `rpcallowip=0.0.0.0/0`، والمنفذ 8332 غير مكشوف.

## 3) bitcoin.conf مرجعي (mainnet موثوق)

```ini
# أداء وتخزين
dbcache=450
maxconnections=125
blocksonly=0

# واجهة RPC محلية فقط
server=1
rpcbind=127.0.0.1
rpcallowip=127.0.0.1
rpcauth=<سطر rpcauth من الخطوة 2>

# فهرسة مفيدة لأدواتك
txindex=1
blockfilterindex=1
peerblockfilters=1

# سجلات محدودة
debuglogfile=~/.bitcoin/debug.log
maxlogfiles=5
```

## 4) الخدمة (systemd)

```ini
# /etc/systemd/system/bitcoind.service
[Unit]
Description=Bitcoin Core daemon
After=network-online.target
Wants=network-online.target

[Service]
User=bitcoin
Group=bitcoin
Type=notify
ExecStart=/usr/local/bin/bitcoind -conf=/home/bitcoin/.bitcoin/bitcoin.conf
Restart=on-failure
TimeoutStopSec=600
LimitNOFILE=8192

[Install]
WantedBy=multi-user.target
```

```bash
sudo systemctl daemon-reload && sudo systemctl enable --now bitcoind
sudo systemctl status bitcoind --no-pager
```

## 5) المحفظة — دورة آمنة

```bash
# 1) إنشاء محفظة وصفية مشفّرة من البداية (لا تشفير محفظة قائمة)
./build/bin/bitcoin-cli -named createwallet wallet_name="ref-01" passphrase="استخدم مدير أسرار، لا هذا النص"

# 2) نسخة احتياطية عبر RPC (لا cp للملف وهو يعمل)
./build/bin/bitcoin-cli -rpcwallet="ref-01" backupwallet /media/usb/backup-ref-01.dat

# 3) التحقق
./build/bin/bitcoin-cli -rpcwallet="ref-01" getwalletinfo

# 4) الاستعادة على جهاز آخر
./build/bin/bitcoin-cli restorewallet "restored" /media/usb/backup-ref-01.dat
```

- الناسخ بلا `backupwallet` قد يكون في حالة غير متسقة.
- التشفير يحمي المفاتيح الخاصة فقط؛ المعاملات والمفاتيح العامة تبقى ظاهرة.
- فقدان كلمة المرور = فقدان العملات؛ لا استعادة.
- نسخة أسبوعية على وسيط غير متصل، مع اختبار استعادة دوري.
- المحافظ القديمة (ما قبل 0.13) غير HD: نسخ احتياطي كل 100 مفتاح.
- `migratewallet` يحوّل المحفظة القديمة إلى وصفية؛ ينشئ `<name>_watchonly` و`<name>_solvables` وقد يترك `<name>-<ts>.legacy.bak`.

## 6) المراقبة والتنبيه

```bash
bitcoin-cli getblockchaininfo | jq '{blocks, headers, verificationprogress, pruned}'
bitcoin-cli getpeerinfo | jq 'length'
bitcoin-cli -rpcwallet="ref-01" getbalances
```

- تنبيه إذا `headers - blocks > 10` لمدة ساعة، أو `verificationprogress` لا يتقدّم.
- تنبيه إذا نزل عدد الاتصالات تحت 8.
- افحص `debug.log` بحثًا عن `ERROR` يوميًا.

## 7) ترقية

```bash
git -C ~/bitcoin fetch --tags
git -C ~/bitcoin checkout v29.x
cmake --build build -j"$(nproc)"
sudo systemctl stop bitcoind && sudo systemctl start bitcoind
bitcoin-cli getnetworkinfo | jq .subversion
```

يُوقف عند كل `-reindex` متطلب في ملاحظات الإصدار؛ لا يُتخطى.

## 8) خطة الكوارث

| الحدث | الإجراء |
|---|---|
| فساد `chainstate` | إيقاف → `-reindex-chainstate` → تشغيل |
| قرص ممتلئ | `prune=<MiB>` أو نقل `blocks/` لقرص أكبر |
| انقطاع التيار | تحقّق تلقائي عند الإقلاع؛ إن فشل → `-reindex` |
| فقدان المحفظة | استعادة من `backupwallet` → `restorewallet` → rescan |
| تسريب مفتاح | محفظة جديدة، تحويل الأرصدة، إبطال النسخ القديمة |
