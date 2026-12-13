# BASELINE — قاعدة الأساس

«قاعدة الأساس» هنا ليست الكود، بل الشروط التي تجعل أي بناء لاحق قابلًا للمقارنة والتحقق. كل بند إمّا مقيس أو غير موجود؛ لا تقديرات.

## 1) الطبقة الصلبة (Hard floor)

| البند | الحد الأدنى | لماذا |
|---|---|---|
| المصدر | وسم إصدار مثبّت + `git describe` مطبوع | يمنع بناءً لا يمكن إعادته |
| المترجم | `g++ --version` مطبوع | سلوك البناء يتغيّر بتغيّر GCC |
| نظام التشغيل | إصدار Ubuntu مطبوع (`lsb_release -ds`) | حزم النظام تختلف |
| CMake | ≥ 3.22 | متطلب Bitcoin Core الحالي |
| الذاكرة | ≥ 1.5 GB للبناء | المترجم يستهلك فعليًا |
| القرص | ≥ 30 GB للبناء، ≥ 700 GB لتشغيل mainnet | البلوكشين |
| الاختبارات | `ctest` 100% أو تفسير مكتوب لكل فشل | لا «نجاح تقريبي» |

## 2) سجل البيئة (يُملأ حرفيًا من مخرجات الأوامر)

```bash
echo "date:      $(date -u +%FT%TZ)"
echo "os:        $(lsb_release -ds 2>/dev/null || cat /etc/os-release | grep PRETTY)"
echo "kernel:    $(uname -srm)"
echo "gcc:       $(gcc -dumpfullversion) / clang: $(clang --version 2>/dev/null | head -1)"
echo "cmake:     $(cmake --version | head -1)"
echo "cpu:       $(nproc) cores, $(grep -m1 'model name' /proc/cpuinfo | cut -d: -f2)"
echo "ram_gb:    $(awk '/MemTotal/{printf "%.1f", $2/1048576}' /proc/meminfo)"
echo "disk_free: $(df -h . | awk 'NR==2{print $4}')"
```

يُلصق الناتج في `CHECKSUMS.md` تحت نفس البصمات. بناء بلا هذا السطر غير قابل للنسب.

## 3) الحواجز (Non-negotiables)

1. لا بناء من `main` يدخل سجل المرجعية.
2. لا `rpcuser/rpcpassword` نصّية؛ `rpcauth` أو كوكي.
3. `datadir` مملوك لمستخدم غير جذري بصلاحية 700.
4. منفذ 8332 لا يُكشف على الإنترنت؛ إن احتجت بعيدًا فـTor/I2P أو SSH tunnel.
5. الثنائيات لا تُوزّع بلا `SHA256SUMS` + توقيع GPG.
6. المحافظ: نسخة احتياطية للبذرة (`dumpwallet`/descriptor) قبل أي معاملة حقيقية.

## 4) معيار «منجَز» (Definition of Done) لكل بناء

- [ ] وسم مطبوع ومطابق
- [ ] `cmake --build` بلا تحذيرات قاتلة
- [ ] `ctest` مكتمل ومُفسَّر
- [ ] `SHA256SUMS` مرفقة
- [ ] سطر بيئة مُلصق في `CHECKSUMS.md`
- [ ] فتح Issue وربطه بالـcommit عند أي انحراف

## 5) الفجوات المعروفة (Known gaps)

- لا بصمة حقيقية مُسجَّلة بعد — تُملأ من تشغيل Actions (#1) أو بناء محلي.
- لا توقيع GPG بعد — `gpg --detach-sign CHECKSUMS.md` عند نضوج النسخة.
- لا خادم مرجعي دائم بعد — التشغيل التجريبي على regtest فقط.
