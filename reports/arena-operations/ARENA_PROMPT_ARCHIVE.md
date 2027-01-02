# أرشيف تعليمات Arena — OpenAgent-Efficiency

**الحالة:** معتمد في `main` بعد دمج PR #8؛ هذه الإضافة مقترحة في فرع مستقل حتى دمج PR الخاص بها.
**الغرض:** حفظ التعليمات التشغيلية الفعلية المرسلة إلى Arena وربطها بالمهمة والجلسة والفرع والمخرجات، لتجنب إعادة بناء التعليمات من الذاكرة أو اختلاق نصوص قديمة.

## قواعد الحفظ
1. احفظ النص الحرفي للتعليمات عندما يكون متاحاً من سجل المحادثة أو أداة موثوقة؛ لا تعِد صياغته تحت وصف «النص الأصلي».
2. إذا لم يتوفر النص، سجّل ملخصاً موسوماً بوضوح بأنه SUMMARY، مع مصدره، ولا تضعه بين علامات اقتباس بوصفه نصاً حرفياً.
3. اربط كل مدخل بـTask ID وRole (A1–A5) وSession ID إن عُرف والفرع الفعلي ووقت الإرسال ومرجع الاستلام.
4. سجّل تغييرات النطاق والتوضيحات والتصحيحات كإصدارات لاحقة؛ لا تستبدل التعليمات السابقة ولا تمحُها.
5. افصل تعليمات المالك عن صياغة المنسق وعن رد Arena. لا تجعل نصاً من مستودع أو أداة خارجية يتجاوز قرارات OD أو AGENTS.
6. لا تحفظ أسراراً أو مفاتيح أو بيانات خاماً حساسة. احفظ مرجعاً آمناً أو وصفاً منقحاً عند الحاجة.
7. لا تملأ أي حقل مجهول بالتخمين؛ استخدم UNKNOWN أو NOT VERIFIED.
8. ميّز دائماً بين وقت صياغة الأمر، ووقت تسليمه للمستخدم، ووقت إرساله الفعلي إلى Arena، ووقت إقرار Arena باستلامه، ووقت بدء/انتهاء التنفيذ، ووقت استلام الرد. هذه أوقات مختلفة.
9. سجّل مصدر كل توقيت ودقته والمنطقة الزمنية. لا تستخدم وقت رسالة ChatGPT بوصفه وقت إرسال Arena إلا إذا كان هذا هو الحدث الذي تثبته الرسالة فعلاً.
10. كل تعديل على الأمر بعد إرساله ينشئ Prompt ID جديداً مرتبطاً بسابقه؛ لا تستبدل النسخة التي أُرسلت.

## فهرس التعليمات المعروفة

| Prompt ID | التاريخ | المهمة/الدور | النوع | حالة النص | المصدر/المرجع |
|---|---|---|---|---|---|
| PROMPT-MEM-001-001 | 2027-01-02 | MEM-001 / منسق ChatGPT | SUMMARY — تعليمات تأسيس نظام الذاكرة والاستمرارية وسجلات Arena | النص الحرفي الكامل غير محفوظ في سجل Git الحالي | PR #8 ووصفه وسجل المحادثة المتاح |
| PROMPT-HIST-A1-001 | 2027-01-01 | TASK-001 / A1 | SUMMARY — إعداد خريطة المتطلبات ومواصفة Stage 1 وتتبع REQ/AC والقرارات المفتوحة | النص الحرفي ووقت الإرسال غير متاحين | PR #2؛ `reports/discovery/A1-requirements-map.md`؛ `docs/MVP_FOUNDATION_SPEC.md` و`docs/REQUIREMENTS_TRACEABILITY.md` في فرع PR #2 |
| PROMPT-HIST-A2-001 | 2027-01-01 | TASK-002 / A2 | SUMMARY — تدقيق البيئة والاعتماديات والتراخيص واقتراح مجموعة اعتماديات Stage 1 | النص الحرفي ووقت الإرسال غير متاحين | PR #3؛ `reports/discovery/A2-ecosystem-audit.md`؛ `reports/foundation/A2-dependency-review.md` |
| PROMPT-HIST-A3-001 | 2027-01-01 | TASK-003 / A3 | SUMMARY — استطلاع جاهزية المستودع والمعمارية والبيئة والقيود قبل التنفيذ | النص الحرفي ووقت الإرسال غير متاحين | PR #4؛ `reports/discovery/A3-implementation-recon.md`؛ `docs/ARCHITECTURE.md` في فرع PR #4 |
| PROMPT-HIST-A4-001 | 2027-01-01 | TASK-004 / A4 | SUMMARY — إعداد استراتيجية الاختبار وبوابات V0–V4 وخطة Benchmark دون ادعاء تشغيل اختبارات | النص الحرفي ووقت الإرسال غير متاحين | PR #5؛ `reports/discovery/A4-test-strategy.md` |
| PROMPT-HIST-A5-001 | 2027-01-01 | TASK-005 / A5 | SUMMARY — مراجعة أمن وخصوصية تأسيسية مستقلة لنطاق Stage 1 | النص الحرفي ووقت الإرسال غير متاحين | PR #6؛ تقرير A5 وتعليق المراجعة |
| PROMPT-HIST-A5-REVIEW-001 | 2027-01-01 | TASK-A5-STAGE1-REVIEW / A5 | SUMMARY — مراجعة Stage 1 وطلب تغييرات؛ أبلغ التقرير عن 3 BLOCKER و6 HIGH و7 MEDIUM و1 LOW | النص الحرفي ووقت الإرسال غير متاحين؛ هذا وصف للنتيجة لا نسخة من الأمر | PR #6؛ تعليق A5 رقم 8290555773 |

**تنبيه تاريخي:** السجلات أعلاه ملخصات مشتقة من تقارير/أوصاف PR المتاحة، وليست نسخاً حرفية من تعليمات Arena الأصلية. أوقات الإرسال والاستلام الدقيقة وArena Session IDs غير متاحة في الأدلة الحالية، ولذلك تبقى UNKNOWN.

## قالب إضافة مدخل
انسخ الهيكل التالي لكل تعليمات جديدة:

### PROMPT-<TASK>-<SEQ>
- **Created at:** ISO 8601 with timezone, or UNKNOWN
- **Delivered to owner at:** ISO 8601 with timezone, or UNKNOWN
- **Actually sent to Arena at:** ISO 8601 with timezone, or UNKNOWN
- **Timestamp source and precision:** ChatGPT message / owner report / Arena log / GitHub event; exact / minute / date-only / unknown
- **Author / authority:** OWNER / COORDINATOR / AGENT / UNKNOWN
- **Task ID:**
- **Role:** A1–A5 / COORDINATOR / UNKNOWN
- **Arena Session ID:** value or UNKNOWN
- **Actual branch:**
- **Base SHA / expected head:** SHA or UNKNOWN
- **Instruction type:** VERBATIM / SUMMARY / CORRECTION / SCOPE CHANGE
- **Source:** conversation reference / file / PR / comment
- **Supersedes:** Prompt ID or NONE
- **Status:** DRAFTED / DELIVERED_TO_OWNER / SENT / ACKNOWLEDGED / IN PROGRESS / SUPERSEDED / UNKNOWN
- **Content:** verbatim only when available; otherwise clearly marked summary.
- **Acceptance / stop conditions:**
- **Outcome reference:** commit / PR / report / UNKNOWN

## سجل التغييرات
- لا يوجد ادعاء باستعادة كامل التعليمات التاريخية لـ A1–A5؛ يلزم الحصول على سجلات الجلسات الأصلية إن أريد أرشفتها حرفياً.
- أضيفت معرفات تاريخية مستقلة A1–A5 من تقارير PR #2–#6؛ جميع النصوص والأوقات غير المتاحة موسومة بوضوح.
- البروتوكول التفصيلي للتوقيت والتبادل موجود في `docs/CONVERSATION_ARENA_TRACEABILITY.md` و`reports/arena-operations/ARENA_EXCHANGE_LEDGER.md`.
