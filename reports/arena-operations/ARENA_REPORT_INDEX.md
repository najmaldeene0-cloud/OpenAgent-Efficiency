# فهرس تقارير Arena

وجود التقرير في PR لا يعني وجوده في main أو اعتماده.

| التقرير | الوكيل | المهمة | المسار | PR/commit | النوع والحالة |
|---|---|---|---|---|---|
| A1 Requirements Map | A1 | TASK-001 | reports/discovery/A1-requirements-map.md | #2 / 96dceeb | متطلبات؛ OPEN غير مدمج |
| A1 MVP Foundation Spec | A1 | TASK-001 extension | docs/MVP_FOUNDATION_SPEC.md | #2 / 96dceeb | مواصفة؛ OPEN غير مدمج |
| A1 Requirements Traceability | A1 | TASK-001 extension | docs/REQUIREMENTS_TRACEABILITY.md | #2 / 96dceeb | تتبع؛ OPEN غير مدمج |
| A2 Ecosystem Audit | A2 | TASK-002 | reports/discovery/A2-ecosystem-audit.md | #3 / bdce1ce438f3b775d6212358b68b06c3ad47ad63 | استطلاع؛ OPEN |
| A2 Dependency Review | A2 | TASK-002 | reports/foundation/A2-dependency-review.md | #3 / d11303e6bc4286511aae90f9a7809f04cc50f6fd | اعتماديات؛ OPEN غير مدمج |
| A3 Implementation Recon | A3 | TASK-003 | reports/discovery/A3-implementation-recon.md | #4 / beb0036ac30747b02668fe9b183898c1056163ed | جاهزية؛ OPEN |
| A3 Rust Architecture | A3 | TASK-003 | reports/foundation/A3-rust-architecture.md | #4 / 350f97e8de3bbe69ff0c03f828a450431dddc5fe | معمارية Stage 1؛ OPEN |
| A4 Test Strategy | A4 | TASK-004 | reports/discovery/A4-test-strategy.md | #5 / 2989257c791d437e79a977cf062d1d1921a2d27f | استراتيجية؛ OPEN |
| A5 Security Review | A5 | TASK-005 | reports/discovery/A5-security-review.md | #6 / 5d3105e8e985d66e31533d1548ae9d258c457d90 | أمن؛ OPEN |
| A5 Foundation Review | A5 | TASK-A5-STAGE1-REVIEW | reports/foundation/A5-foundation-review.md | #6 / 65912e2d336b222f1099923ad063adca28852780 | مراجعة؛ CHANGES REQUESTED |
| Arena Prompt Archive | Coordinator | MEM-001 | reports/arena-operations/ARENA_PROMPT_ARCHIVE.md | #8 / latest branch head | سجل تعليمات؛ التاريخ الحرفي غير مكتمل وموسوم بوضوح |
| Arena Environment Log | Coordinator | MEM-001 | reports/arena-operations/ARENA_ENVIRONMENT_LOG.md | #8 / latest branch head | سجل جلسات وبيئات؛ runtime الحالي NOT VERIFIED |
| Arena Session Report Template | Coordinator | MEM-001 | reports/arena-operations/templates/ARENA_SESSION_REPORT.md | #8 / latest branch head | قالب تسليم إلزامي؛ لم يثبت استخدامه بعد |
| Arena Evidence Index | Coordinator | MEM-001 | reports/arena-operations/ARENA_EVIDENCE_INDEX.md | #8 / latest branch head | فهرس أدلة وحدودها؛ تاريخي/وثائقي |
| Arena Independent Review Ledger | Coordinator | MEM-001 | reports/arena-operations/ARENA_REVIEW_LEDGER.md | #8 / latest branch head | سجل مراجعات مستقل؛ self-check مفصول عن المراجعة المستقلة |
| MEM-001-AUDIT / FIX-02 correction record | UNKNOWN (identity/independence NOT VERIFIED) | MEM-001-AUDIT | PR #9 diff + VER-029..VER-033 + REV-008 | #9 / 1ebebb88d02d20f23e3b8d8b7485ce68515429c1 | Historical correction PR; superseded by PR #10; do not merge separately |
| A4 MVP Test Plan | A4 | TBD | reports/foundation/A4-mvp-test-plan.md | لا يوجد | NOT CREATED وفق السجل الحالي |

## متطلبات تسجيل أي تقرير جديد
العنوان والكاتب والمهمة والفرع وcommit SHA الكامل وPR والمسار وتاريخ الإنشاء/التحديث والملخص والأدلة والقيود وحالة المراجعة وما الذي حل محله إن كان superseded.

**تصحيح 2027-01-02 (تدقيق MEM-001-AUDIT؛ الاستقلالية NOT VERIFIED):** نُقلت صفوف تقارير MEM-001 الخمسة المنفصلة سابقاً بعد هذا الفقرة إلى الجدول أعلاه دون حذف محتواها؛ صُحح SHA تقرير A3 التالف، ونُسب تقرير الاستطلاع إلى commitه الصحيح beb0036ac30747b02668fe9b183898c1056163ed، وأُضيف صف وثيقة معمارية A3، وكُمّلت SHAs القصيرة bdce1ce و5d3105e بالتحقق من GitHub API.

| MEM-001-AUDIT-FINAL-RECHECK | ChatGPT coordinator | MEM-001-AUDIT-FINAL-RECHECK | docs/PROJECT_STATE.md + docs/VERIFICATION_LOG.md + Arena operation ledgers | #10 / c5ae8d27844f80e44fe39f0040fa047bc17111ec (HEAD at PR #10 creation; latest read live from PR #10) | Consolidated corrections targeting PR #8; owner review pending; PR #9 superseded |


| COORD-SYNC-2027-01-02 | ChatGPT coordinator | COORD-SYNC-2027-01-02 | reports/reviews/COORD-SYNC-2027-01-02.md | `agent/chatgpt/project-sync-2027-01-02-r2` / `ca4cf2c8c0097fa6f049baf22c7cb4a9b1ebde64` | تقرير مزامنة V0؛ مبني على main `c7fbb7f7e9b09cb97c865d410fe1cde172b5291f`؛ غير مدمج؛ لا يثبت product tests أو Arena runtime |


| COORD-SYNC-2027-01-02-ERRATA | ChatGPT coordinator | COORD-SYNC-2027-01-02 | reports/reviews/COORD-SYNC-2027-01-02.md | PR #24 / branch `agent/chatgpt/project-sync-2027-01-02-r2` | نسخة مصححة بعد PR #21–#23؛ PR #24 scope narrowed إلى 4 ملفات غير متداخلة مع PR #21؛ غير مدمج |
| REVIEW-PR21-PR22-ERRATA | ChatGPT coordinator | REVIEW-PR21-PR22-CORRECTIVE | reports/reviews/REVIEW-PR21-PR22-CORRECTIVE-2027-01-02.md | PR #23 / branch `agent/chatgpt/review-pr21-pr22-corrections` / commit `c662c5d8ecb31314aea9b1e916122037f4869a0b` | إضافة errata: PR #21 سجلاته متأخرة عن metadata؛ PR #22 النصي corrected؛ GOV-02 ليس مخالفة مؤكدة؛ غير مدمج |

| MEM-002-CORRECTION | ChatGPT coordinator | MEM-002 | docs/PROJECT_STATE.md + docs/VERIFICATION_LOG.md + ten PR21 continuity files | PR #21 / `agent/chatgpt/mem-final-closeout-pr20-2027-01-02` / `358ab505606f3c70a2bd99baddfa4d321fbff13b` | تم توثيق لقطة ما قبل التصحيح 32/0 ثم تحديث HEAD الحي إلى 42/0؛ MEM-002 RESOLVED توثيقياً؛ PR غير مدمج |


| COORD-SYNC-2027-01-02 — post-merge errata | ChatGPT coordinator | COORD-SYNC-2027-01-02 | reports/reviews/COORD-SYNC-2027-01-02.md | PR #24 / branch `agent/chatgpt/project-sync-2027-01-02-r2` / commit `2118ff1914c81c65d8fa34bdad48eb6e88ccbb77` | ملحق مزامنة بعد دمج PR #21/#25؛ main `b51d2c3...`؛ يسجل PR #26/#27 overlap؛ OPEN / NOT MERGED |
