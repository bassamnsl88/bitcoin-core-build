# حالة العمل

تُقرأ هذه الصفحة وحدها لاستئناف العمل. آخر تحديث: 2026-12-13.

## الموضع الحالي

- المستودع: `bassamnsl88/bitcoin-core-build`.
- PR #1 مدموج في `4638303`.
- فرع العمل: `add-baseline-audit-ci`، آخر commit `ca5d078`، والـPR المفتوح #5:
  https://github.com/bassamnsl88/bitcoin-core-build/pull/5
- اختبار main مرتبط بالـcommit `a05da2220748ac4f1c2f06001179841aeb440f3e`.
- PR #1: https://github.com/bassamnsl88/bitcoin-core-build/pull/1 — **مدموج**.

## أُنجز

- `.github/workflows/build.yml`: `libevent-dev` + فحص `pkg-config`، بناء وسم مثبّت،
  اختبارات CTest، وبصمات artifact.
- `.github/workflows/report-build-failure.yml` للبناء الأسبوعي ومراقبة الفشل،
  و`.github/CODEOWNERS` و`.github/PULL_REQUEST_TEMPLATE.md`.
- `docs/VERIFY.md`, `docs/GOVERNANCE.md`, `docs/AUDIT.md`,
  `docs/CONTINUITY.md`, `STATE.md`, `CONTRIBUTING.md` و`LICENSE`.
- `scripts/audit_baseline.py`: فحص القاعدة (وجود الملفات + YAML + منطق البصمات + لا أسرار).
- `scripts/activate-baseline.sh`: نفس الفحص على خادم فيه bash.

## القاعدة الأساسية — مُفعّلة

- سُجّلت بصمات التشغيل الناجح #8 في `CHECKSUMS.md` (bitcoind و bitcoin-cli).
- آخر فحص محلي: 21/21 ملفًا موجود، ملفّا الـworkflow صالحان، الصلاحيات
  `contents: read` و`actions: read + issues: write`، لا أسرار، 0 نقائص.
- `README.md` صار يذكر `libevent-dev` وخطوات الفحص.
- يضيف PR #5 فحص `python3 scripts/audit_baseline.py` مباشرة بعد checkout؛
  أُدرج `docs/BRANCH-PROTECTION.md` ضمن الملفات المطلوبة.

## لم يُنجز

- لم يُنشأ توقيع GPG.
- حماية الفرع على `main` تحتاج إعدادًا يدويًا من إعدادات المستودع (لا تُدار من الملفات).
- لم يُلاحظ بعد إنشاء Issue تلقائي من `report-build-failure.yml`.

## تشغيل build-and-verify على main

- التشغيل #16: https://github.com/bassamnsl88/bitcoin-core-build/actions/runs/49057184674
- commit: `a05da2220748ac4f1c2f06001179841aeb440f3e` على `main`، الحدث `push`.
- الحالة عند آخر تحقق: `in_progress`؛ نجحت التبعيات وسجل البيئة وجلب المصدر
  والتهيئة. خطوة `Build` ما زالت جارية؛ لم تُحسم نتيجة التشغيل أو مدته النهائية.
- بدأ التشغيل `2026-12-13T02:36:02Z`، وبدأت المهمة `02:39:38Z`؛ مدة البناء
  النهائية تُسجّل بعد اكتماله.

## الخطوة التالية الفورية

1. انتظر اكتمال التشغيل #16 على `main` وسجّل الحالة والمدة النهائيتين هنا.
2. افحص تشغيل PR #5 ووافق على Actions إذا تطلب ذلك؛ أصلح أي فشل في الفرع نفسه.
3. فعّل حماية الفرع على `main` من Settings → Branches، وقرر لاحقًا بشأن توقيع GPG.
