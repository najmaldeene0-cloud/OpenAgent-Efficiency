# سجل المشكلات والحلول — OpenAgent-Efficiency

الحالات: OPEN / IN PROGRESS / RESOLVED / BLOCKED / NOT VERIFIED. لا تغلق مشكلة بمجرد اقتراح حل؛ يلزم دليل.

| ID | الأولوية | المشكلة | المصدر | الحالة | الخطوة التالية |
|---|---|---|---|---|---|
| AF-01 | BLOCKER | غياب reports/foundation/A4-mvp-test-plan.md | PR #6 | OPEN | حسم الحاجة؛ عقد مستقل إن لزم |
| AF-02 | BLOCKER | تصادم معرفات U-01..U-15 بين A1 وA3 | PR #6 | OPEN | توحيد المعرفات والمصادر |
| AF-03 | BLOCKER | Redaction-first غير ملزم في نوع/واجهة ArtifactStore | PR #6 | OPEN | تحويله إلى invariant قابل للاختبار |
| AF-04 | HIGH | غياب أنماط التحرير وعلامات الاستبدال وhold-back | PR #6 | OPEN | تحديد مواصفة redaction |
| AF-05 | HIGH | كاشف سري ثانٍ غير معرف في Summary | PR #6 | OPEN | حسم دوره أو إزالته |
| AF-06 | HIGH | تعارض نطاق parsers في الشريحة الأولى | PR #6 | OPEN | تجميد allowlist |
| AF-07 | HIGH | تعارض تعريف V0–V4 مع OD-08 | PR #6 | OPEN | توحيد التعريف وفق OD-08 |
| AF-08 | HIGH | نطاق تنقيح metadata غير محدد | PR #6 | OPEN | تحديد الحقول والسياسة |
| AF-09 | HIGH | orphan recovery والتزامن ونوافذ السباق غير محسومة | PR #6 | OPEN | تعريف بروتوكول الاسترداد والاختبارات |
| AF-10..AF-17 | MEDIUM/LOW | مسائل قبول واختبار ومعرفات وexit_status وملخصات وتحديث وثائق وتشويه نصي | PR #6 | OPEN | مراجعة كل بند من تقرير A5 وإسناد مالك |
| ENV-01 | BLOCKED | لا توجد بيئة Rust/Cargo في بيئة الاستكشاف السابقة | HANDOVER وPR #3/#4 | BLOCKED | تحقق من بيئة تنفيذ معتمدة قبل V1 |
| GOV-01 | OPEN | فروع PRs قديمة أو أسماء Arena لا تطابق النمط | PROJECT_STATE وAGENTS | OPEN | فحص كل فرع؛ لا rebase/merge تلقائي |

عند الإغلاق أضف الحل المنفذ وcommit/PR وأمر التحقق والنتيجة والتاريخ. إذا لم يوجد تحقق فاستخدم NOT VERIFIED.
