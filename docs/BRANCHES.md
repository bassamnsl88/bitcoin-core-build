# الفروع — الأصل والنسخة المحدّثة

يحفظ هذا المستودع الأساسيات في فرعين مستقلين، لكل منهما غرض واضح،
و`main` هو المدمج النهائي منهما.

## `baseline-original` — الأصل

- الـcommit: `a05da22207` (نفس التزام `main` قبل الدمج).
- المحتوى: 21 ملفًا — النسخة المرجعية الأولى بعد تفعيل القاعدة الأساسية
  وتسجيل بصمات `v29.0`، مع `libevent-dev` في `README.md`.
- الغرض: مرجع ثابت للمقارنة وإعادة الإنتاج. لا يُعدَّل؛ أي تطوير يذهب إلى
  `baseline-updated`.

## `baseline-updated` — النسخة المحدّثة

- الـcommit: `98849351b6`.
- المحتوى: 22 ملفًا — الأصل نفسه زائد:
  - `.github/workflows/build.yml` (+3): خطوة `python3 scripts/audit_baseline.py`
    قبل تثبيت التبعيات، فيفشل CI فورًا إن نقص أي ملف من القاعدة.
  - `docs/BRANCH-PROTECTION.md` (جديد): ضبط حماية `main` يدويًا
    (طلب PR قبل الدمج، منع force-push، منع الحذف).
  - `scripts/audit_baseline.py` (+1/−1): إدراج `docs/BRANCH-PROTECTION.md`
    في قائمة الملفات المطلوبة.
  - `STATE.md` (+21/−5): تحديث الحالة ونتيجة التشغيل.
- الغرض: الفرع الذي تُبنى عليه التغييرات الجديدة، ومنه تُدمج إلى `main`.

## العلاقة بـ `main`

| الفرع | الـcommit | الملفات | العلاقة بـ main |
|---|---|---|---|
| `baseline-original` | `a05da22207` | 21 | سلف مباشر (`main` كان عليه ثم زاد) |
| `baseline-updated` | `98849351b6` | 22 | مدموج في `main` عبر `5a46947df22e` |

`main` بعد الدمج: `5a46947df22e` (Merge baseline-updated into main)، ويحتوي 22 ملفًا.

## قواعد العمل

1. لا تُدفع تغييرات مباشرة إلى `baseline-original` — هو مرجع مقارنة.
2. التطوير يكون على `baseline-updated` ثم PR إلى `main`.
3. الدمج إلى `main` يحتاج موافقة المالك؛ الوكيل لا يدمج بنفسه.
4. كل تغيير في القاعدة يجب أن يمرّ على `scripts/audit_baseline.py` بلا نقائص.
5. الفروع القديمة (`develop-baseline-ci-verify`, `add-baseline-audit-ci`) أُغلقت
   مهامها ولم تبقَ لها تغييرات غير مدموجة.

## التحقق

```bash
git fetch origin baseline-original baseline-updated
git diff --stat baseline-original..baseline-updated
```

أو داخل Tester:

```bash
python3 tools/fetch_repo_portable.py --repo bassamnsl88/bitcoin-core-build --ref baseline-original --out orig
python3 tools/fetch_repo_portable.py --repo bassamnsl88/bitcoin-core-build --ref baseline-updated --out upd
```
