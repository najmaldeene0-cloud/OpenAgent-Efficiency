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
| MEM-001-AUDIT / FIX-02 + final recheck record | UNKNOWN (identity/independence NOT VERIFIED) | MEM-001-AUDIT | PR #9 diff + docs/VERIFICATION_LOG.md (VER-029..VER-033) + ARENA_REVIEW_LEDGER.md (REV-008) — no standalone report file |  #9 / 1ebebb88d02d20f23e3b8d8b7485ce68515429c1 (remote PR #9 HEAD confirmed 2027-01-02T15:47:35.885Z; 2 commits / 14 files) | سجل تصحيح F-01..F-08؛ PR #9 OPEN targeting PR #8 branch |
| A4 MVP Test Plan | A4 | TBD | reports/foundation/A4-mvp-test-plan.md | لا يوجد | NOT CREATED وفق السجل الحالي |

## متطلبات تسجيل أي تقرير جديد
العنوان والكاتب والمهمة والفرع وcommit SHA الكامل وPR والمسار وتاريخ الإنشاء/التحديث والملخص والأدلة والقيود وحالة المراجعة وما الذي حل محله إن كان superseded.

**تصحيح 2027-01-02 (تدقيق MEM-001-AUDIT؛ الاستقلالية NOT VERIFIED):** نُقلت صفوف تقارير MEM-001 الخمسة المنفصلة سابقاً بعد هذا الفقرة إلى الجدول أعلاه دون حذف محتواها؛ صُحح SHA تقرير A3 التالف، ونُسب تقرير الاستطلاع إلى commitه الصحيح beb0036ac30747b02668fe9b183898c1056163ed، وأُضيف صف وثيقة معمارية A3، وكُمّلت SHAs القصيرة bdce1ce و5d3105e بالتحقق من GitHub API.
