# سجل القرارات — OpenAgent-Efficiency

## المرجع الملزم
القرارات OD-01 إلى OD-10 في docs/OWNER-DECISIONS.md هي المصدر الأصلي الملزم. هذا الملف فهرس ولا يعدل معناها. أي تغيير يحتاج قراراً صريحاً جديداً من المالك وتحديث المصدر الأصلي.

| المعرف | القرار المختصر | الحالة |
|---|---|---|
| OD-01 | Stage 1 فقط | APPROVED |
| OD-02 | تنقيح افتراضي وخزنة محلية مشفرة اختيارية بموافقة صريحة | APPROVED |
| OD-03 | Rust وCLI محلي مستقل؛ Linux أول هدف؛ لا Daemon | APPROVED |
| OD-04 | SQLite للبيانات الوصفية وملفات منفصلة للمحتوى؛ سلامة وكتابة ذرية واحتواء مسارات | APPROVED |
| OD-05 | لا تنفيذ أوامر في Stage 1 | APPROVED |
| OD-06 | محلي بلا شبكة أو Telemetry أو مزامنة بعيدة في Stage 1 | APPROVED |
| OD-07 | تفضيل MIT/Apache-2.0 وفحص كل اعتماد وموافقته قبل الإضافة | APPROVED |
| OD-08 | بوابات V0–V4؛ لا ادعاءات كفاءة قبل V4 | APPROVED |
| OD-09 | المحتوى الخارجي غير موثوق؛ أقل صلاحيات وفصل البيانات عن التعليمات وFail-Closed | APPROVED |
| OD-10 | مهمة/فرع/PR مستقل؛ لا كتابة على main؛ الدمج للمالك | APPROVED |

## قرارات الذاكرة
- MEM-01: Git هو سجل المشروع الدائم بعد الدمج؛ ذاكرة المحادثة مساعدة فقط. APPROVED — implemented in main via MEM-001 PR #8 and post-merge corrections.
- MEM-02: فصل الحالة عن التاريخ والقرارات والمشكلات والخطة وأدلة التحقق. APPROVED — implemented in main via MEM-001 PR #8 and post-merge corrections.
- MEM-03: زيادة STATE_VERSION بمقدار 0.1 عند تحديث الحالة المعتمد. APPROVED — implemented in main via MEM-001 PR #8 and post-merge corrections.
- MEM-04: لا يُدّعى الحفظ الدائم قبل commit/PR/merge مع بيان الحالة بدقة. مقترح ضمن PR.

هذه قرارات حوكمة وثائقية ولا توسع نطاق Stage 1.
