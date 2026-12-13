# حماية فرع `main`

إعدادات حماية الفروع لا تُفعّل بملفات المستودع؛ يجب على مالك المستودع ضبطها
يدويًا في GitHub:

1. افتح المستودع ثم **Settings → Code and automation → Branches**.
2. ضمن **Branch protection rules** اختر **Add rule** (أو **Add branch protection rule**).
3. أدخل `main` في **Branch name pattern**.
4. فعّل **Require a pull request before merging** لمنع الدفع المباشر إلى `main`.
5. اترك **Allow force pushes** غير محددًا.
6. اترك **Allow deletions** غير محددًا.
7. احفظ القاعدة، ثم تحقق من ظهورها وتطبيقها على `main`.

تحتاج إدارة هذه الإعدادات إلى صلاحية إدارية للمستودع. راجع القاعدة بعد تغيير
إعدادات المستودع أو الأدوار؛ لا تُعدّل إعدادات فرع محمي يدويًا عبر أوامر Git.
