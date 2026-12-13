# حالة العمل

تُقرأ هذه الصفحة وحدها لاستئناف العمل. آخر تحديث: 2026-12-13.

## الموضع الحالي

- المستودع: `bassamnsl88/bitcoin-core-build`.
- الفرع: `main` (PR #1 مدموج في `4638303`).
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
- آخر فحص محلي: 20/20 ملفًا موجود، ملفّا الـworkflow صالحان، الصلاحيات
  `contents: read` و`actions: read + issues: write`، لا أسرار، 0 نقائص.
- `README.md` صار يذكر `libevent-dev` وخطوات الفحص.

## لم يُنجز

- لم يُنشأ توقيع GPG.
- حماية الفرع على `main` تحتاج إعدادًا يدويًا من إعدادات المستودع (لا تُدار من الملفات).
- لم يُلاحظ بعد إنشاء Issue تلقائي من `report-build-failure.yml`.

## الخطوة التالية الفورية

1. فعّل حماية الفرع على `main` من Settings → Branches.
2. شغّل `build-and-verify` يدويًا مرة على `main` بعد الدمج لتأكيد استمرار النجاح.
3. قرر لاحقًا بشأن توقيع GPG للوسوم.
