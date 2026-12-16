import os
import zipfile

RUN_PS1_CONTENT = """#Requires -Version 5.1
Set-StrictMode -Version Latest
$ErrorActionPreference = "Stop"

# 1. تحديد المسار الجذري للمشروع وكافة المسارات الفرعية
$ScriptDir  = Split-Path -Parent $MyInvocation.MyCommand.Path
$BinDir     = Join-Path $ScriptDir "bin"
$SrcDir     = Join-Path $ScriptDir "src"
$DataDir    = Join-Path $ScriptDir "data"
$ConfFile   = Join-Path $SrcDir "bitcoin.conf"
$BlocksDir  = Join-Path $DataDir "blocks"
$ChainDir   = Join-Path $DataDir "chainstate"
$WalletsDir = Join-Path $DataDir "wallets"

# 2. التأكد من وجود مجلدات البيانات وملف الإعدادات bitcoin.conf
foreach ($dir in @($DataDir, $BlocksDir, $ChainDir, $WalletsDir)) {
    if (-not (Test-Path -Path $dir -PathType Container)) {
        New-Item -ItemType Directory -Path $dir -Force | Out-Null
    }
}

if (-not (Test-Path -Path $ConfFile -PathType Leaf)) {
    Write-Error "ملف الإعدادات غير موجود في المسار: $ConfFile"
    exit 1
}

# 3. تحديد مسار bitcoind.exe (أولًا داخل bin\\ ثم عبر PATH)
$BitcoindExe = Join-Path $BinDir "bitcoind.exe"
if (-not (Test-Path -Path $BitcoindExe -PathType Leaf)) {
    $cmd = Get-Command -Name "bitcoind.exe" -ErrorAction SilentlyContinue
    if ($null -ne $cmd) {
        $BitcoindExe = $cmd.Source
    } else {
        Write-Error "لم يتم العثور على bitcoind.exe في '$BinDir' ولا ضمن متغير البيئة PATH."
        exit 1
    }
}

# 4. عرض المسارات وتنفيذ تشغيل العقدة مع bitcoin.conf ومجلد البيانات
Write-Host "تشغيل bitcoind..." -ForegroundColor Cyan
Write-Host "  المسار التنفيذي : $BitcoindExe"
Write-Host "  ملف التكوين    : $ConfFile"
Write-Host "  مجلد البيانات  : $DataDir"

& $BitcoindExe -conf="$ConfFile" -datadir="$DataDir"
exit $LASTEXITCODE
"""


def build_project_zip(zip_filename="bitcoin-core-starter-project.zip"):
    base_dir = "bitcoin_project"
    folders = [
        f"{base_dir}/bin",
        f"{base_dir}/src",
        f"{base_dir}/data/blocks",
        f"{base_dir}/data/chainstate",
        f"{base_dir}/data/wallets",
    ]
    for folder in folders:
        os.makedirs(folder, exist_ok=True)

    files = {
        f"{base_dir}/src/bitcoin.conf": """daemon=1
prune=5000
maxconnections=40
dbcache=1024
disablewallet=0
""",
        f"{base_dir}/README.md": """# هيكل مشروع Bitcoin Core (التكوين الأولي)
- bin/: مسار bitcoind.exe المحلي (الأولوية الأولى قبل PATH)
- src/bitcoin.conf: ملف الإعدادات الأساسي
- data/: مجلدات البيانات (blocks, chainstate, wallets)
- run.sh / run.ps1: سكربتات التشغيل السريع
""",
        f"{base_dir}/run.sh": """#!/usr/bin/env bash
set -e
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
bitcoind -conf="$SCRIPT_DIR/src/bitcoin.conf" -datadir="$SCRIPT_DIR/data"
""",
        f"{base_dir}/run.ps1": RUN_PS1_CONTENT,
        f"{base_dir}/data/blocks/.gitkeep": "",
        f"{base_dir}/data/chainstate/.gitkeep": "",
        f"{base_dir}/data/wallets/.gitkeep": "",
    }

    for path, content in files.items():
        with open(path, "w", encoding="utf-8") as f:
            f.write(content)

    with zipfile.ZipFile(zip_filename, "w", zipfile.ZIP_DEFLATED) as zf:
        for root, _, filenames in os.walk(base_dir):
            for name in filenames:
                full_path = os.path.join(root, name)
                rel_path = os.path.relpath(full_path, base_dir)
                zf.write(full_path, rel_path)

    print(f"تم إنشاء الحزمة بنجاح: {zip_filename}")


if __name__ == "__main__":
    build_project_zip()
