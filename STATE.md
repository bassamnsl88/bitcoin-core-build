# حالة العمل

تُقرأ هذه الصفحة وحدها لاستئناف العمل. آخر تحديث: 2026-12-13.

## الموضع الحالي

- المستودع: `bassamnsl88/bitcoin-core-build`.
- الفرع: `develop-baseline-ci-verify`.
- PR #1 مفتوح إلى `main`: https://github.com/bassamnsl88/bitcoin-core-build/pull/1
- آخر commit معروف قبل تحديث الحوكمة هذا: `c370257` — إضافة قاعدة بناء قابلة للتحقق.
  يتضمن HEAD الحالي هذا التحديث؛ معرّف commit الحالي هو `HEAD` في الفرع نفسه.

## أُنجز

- إعداد `.github/workflows/build.yml` مع `libevent-dev` وفحص `pkg-config`،
  بناء وسم مثبّت، اختبارات CTest وبصمات artifact.
- أضيف `.github/workflows/report-build-failure.yml` للبناء الأسبوعي ومراقبة الفشل،
  و`.github/CODEOWNERS` و`.github/PULL_REQUEST_TEMPLATE.md`.
- أضيفت `docs/VERIFY.md`, `docs/GOVERNANCE.md`, `docs/AUDIT.md`,
  `docs/CONTINUITY.md`, `STATE.md`, `CONTRIBUTING.md` و`LICENSE`.

## لم يُنجز

- لم يُسجّل بعد تشغيل ناجح على أحدث commit في PR؛ التشغيل الناجح الحالي سبق
  إضافات الحوكمة والاستمرارية.
- لم تُسجّل بصمة بناء حقيقية في `CHECKSUMS.md`.
- لم يُنشأ توقيع GPG.
- تغييرات الحوكمة ومراقب الفشل في PR #1 لم تُدمج؛ قد تتطلب حماية الفرع إعدادًا يدويًا.

## حالة CI والمخاطر

- تشغيل PR الأول تطلب موافقة Actions (`action_required`)، ولم يُعتبر نجاحًا.
- نجح التشغيل اليدوي لـ`build-and-verify` على الوسم `v29.0` والـcommit `c370257`:
  اكتمل التثبيت والتهيئة والبناء وCTest ورفع بصمات SHA-256.
  https://github.com/bassamnsl88/bitcoin-core-build/actions/runs/49055751989
- Artifact البصمات:
  https://github.com/bassamnsl88/bitcoin-core-build/actions/runs/49055751989/artifacts/16651902138
- لا تضع أسرارًا أو مفاتيح أو بيانات تشغيل حقيقية في المستودع أو PR أو Issues.
- يحتاج مراقب الفشل إلى دمجه وصلاحية `issues: write`؛ راقب تشغيله للتأكد من إنشاء Issue.

## الخطوة التالية الفورية

1. راجع PR #1 ووافق على Actions المعلّق لتأكيد بناء أحدث commit.
2. افحص تشغيل PR بعد الموافقة وأصلح أي فشل في الفرع نفسه؛ لا تفتح PR ثانيًا.
3. انقل بصمات artifact إلى `CHECKSUMS.md` بعد توثيق سياقها، وقرر لاحقًا بشأن توقيع GPG.
