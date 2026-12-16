# هيكل مشروع Bitcoin Core (التكوين الأولي)

- `bin/`: مسار bitcoind.exe المحلي (الأولوية الأولى قبل PATH).
- `src/bitcoin.conf`: ملف الإعدادات الأساسي (`daemon`, `prune`, `maxconnections`, `dbcache`, `disablewallet`).
- `data/`: مجلدات البيانات (`blocks/`, `chainstate/`, `wallets/`).
- `run.sh`: سكربت تشغيل سريع على Linux / macOS.
- `run.ps1`: سكربت تشغيل سريع على Windows (PowerShell).
- `make_zip.py`: يولّد الحزمة كاملة في `bitcoin-core-starter-project.zip`.

## طريقة التشغيل

### Linux / macOS
```bash
chmod +x run.sh
./run.sh
```

### Windows (PowerShell)
```powershell
.\run.ps1
```

### توليد الحزمة
```bash
python3 make_zip.py
```
