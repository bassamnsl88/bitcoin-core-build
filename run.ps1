#Requires -Version 5.1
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

# 3. تحديد مسار bitcoind.exe (أولًا داخل bin\ ثم عبر PATH)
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
