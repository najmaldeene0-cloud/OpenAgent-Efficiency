# قائمة سلامة ذاكرة المشروع — OpenAgent-Efficiency
**الحالة:** معتمدة في `main` بعد دمج PR #8. لا يُعد أي فحص منفذاً إلا عند تسجيل نتيجة مؤرخة ونطاق ودليل.
**الغرض:** منع تلف سجلات المشروع أو انقطاع الروابط أو تضارب الحالة بين الوثائق وGitHub.

## فحوص بداية الجلسة
- [ ] اقرأ README.md وAGENTS.md وdocs/PROJECT_STATE.md وdocs/PROJECT_MEMORY_SYSTEM.md.
- [ ] تحقق من رأس main وSHA الحالي، ولا تعتمد SHA مخزناً قديماً.
- [ ] تحقق من حالة PRs ذات الصلة: OPEN / CLOSED / MERGED، والفرع وbase/head SHA.
- [ ] قارن PROJECT_STATE مع GitHub؛ سجّل أي اختلاف ولا تصححه بصمت.
- [ ] تحقق من آخر حدث في PROJECT_HISTORY وARENA_ACTIVITY_LOG.
- [ ] افحص سجل المهام والتكامل والتقارير والإخفاقات والمراجعات للملفات المتأثرة.
- [ ] تحقق من وجود ملفات الذاكرة المطلوبة في Git tree.

## فحوص إغلاق الجلسة
- [ ] كل حدث جوهري مسجل مرة واحدة على الأقل في السجل المناسب.
- [ ] كل ادعاء إنجاز مربوط بcommit أو PR أو ملف أو نتيجة أمر.
- [ ] كل Prompt جديد محفوظ كـVERBATIM أو SUMMARY مع مصدره.
- [ ] لكل جلسة Arena تقرير تسليم؛ وإذا غاب، سُجلت الفجوة صراحة.
- [ ] الحالة المحلية والمرفوعة والمفتوحة والمدمجة مفصولة بوضوح.
- [ ] كل اختبار يحمل حالة PASS / FAIL / BLOCKED / NOT RUN مع أمر ونتيجة.
- [ ] STATE_VERSION زيد بمقدار 0.1 عند تحديث الحالة.
- [ ] الروابط الداخلية في الملفات المتغيرة تشير إلى مسارات موجودة.
- [ ] لا أسرار أو بيانات حساسة خام في السجلات أو التقارير.
- [ ] لا تغييرات غير مصرح بها على OD أو main أو ملفات خارج allowlist.

## فحوص دورية
- [ ] فحص تناقض branch/base/head SHAs بين السجلات وGitHub.
- [ ] فحص وجود سجلات مكررة أو مهام تتشارك الملفات دون تصريح.
- [ ] فحص الملاحظات المفتوحة في سجل المراجعات وعدم إغلاقها دون دليل.
- [ ] فحص أن كل إصلاح مرتبط بالمشكلة والسبب والدليل واختبار الانحدار.
- [ ] فحص أن نسخة احتياطية محلية لملفات الذاكرة أُنشئت فقط بإجراء يوافق سياسة المستخدم، والتحقق من سلامتها دون رفعها أو مزامنتها عن بُعد.
- [ ] حفظ نتيجة الفحص وتاريخه والمرجع الذي فُحص.

## سجل فحوص سلامة الذاكرة
| Check ID | Date | Scope | Result | Evidence | Limitations |
|---|---|---|---|---|---|
| MEMCHK-001 | 2027-01-02 | GitHub tree + selected internal links in README and four new Arena files | PASS | PR #8 branch tree; 30 internal links checked across 7 files, 0 broken | Not a full repository-wide link audit; no local backup integrity test. تصحيح 2027-01-02: وصف النطاق هنا (README + أربعة ملفات = 5) لا يطابق «7 ملفات» في الدليل؛ صُحح العدد الشامل في MEMCHK-002 ويُحتفظ بهذا الصف كسجل تاريخي محدود |
| MEMCHK-002 | 2027-01-02 | Full PR #8 scope: all 27 changed files — markdown links, bare URLs, full SHAs, cross-file consistency vs live GitHub PR #2–#8 | PASS | Independent audit from 26335fa788db2b6c99bd01c0e5cc4a4046305e28: 35 markdown links (README 30 + ARENA_REGISTRY 5) + 6 bare URLs, 0 broken; 1 corrupted full SHA found pre-fix and corrected (VER-024). Post-fix recheck required before merge | Documentation scope only; product build/tests/CI NOT RUN; A5 AF-01..AF-17 remain OPEN |
| MEMCHK-003 | 2027-01-02T15:31:42Z..15:31:58Z | FIX-02 recheck: PR #9 head ecf57eb2a7c7cd8c4dd20b0e857c848facd16fdf, all 27 PR #8 files links/SHAs/consistency (post-edit working-tree rerun before commit) | PASS | VER-029..VER-033; 35 markdown links + 6 bare URLs, 0 broken on ecf57eb tree; asserted full SHAs verified via GitHub API (1 labelled historical corrupted quotation excepted, VER-024 preserved as FAIL) | Documentation scope only; independence NOT VERIFIED; CI/product NOT RUN; AF-01..AF-17 OPEN |

## حدود مهمة
- لا توجد عملية خلفية تلقائية تضمن كتابة كل حدث؛ يجب أن يرسل Arena تقرير الجلسة ويحدّث المنسق السجلات.
- لا تُنشأ نسخ احتياطية سحابية أو مزامنة بعيدة؛ OD-06 يحكم بيانات المنتج، وهذه الوثائق لا تمنح استثناءً.
- لا تدّعِ سلامة نسخة احتياطية لم تُنشأ وتُختبر فعلياً.

| MEMCHK-004 | 2027-01-02T15:47:52.722Z | Final GitHub recheck after FIX-02: PR #8/PR #9/main, all PR #9 changed files and link references | PASS | PR #9 head 1ebebb88d02d20f23e3b8d8b7485ce68515429c1; 2 commits / 14 files; PR #8 head 26335fa788db2b6c99bd01c0e5cc4a4046305e28; main f5b970991e9315a332b594ce5303e451f5f93236; 35 Markdown links + 6 bare URLs in the 27-file PR #8 scope, 0 broken references in the checked paths | Documentation/GitHub scope only; CI, product build/tests, Arena runtime and local worktree NOT VERIFIED/NOT RUN |

| MEMCHK-005 | 2027-01-02T15:50:09.125Z | Consolidated PR #10 state, 14-file scope, branch/base relation and recorded status vocabulary | PASS | PR #10 OPEN at head c5ae8d27844f80e44fe39f0040fa047bc17111ec when opened; base PR #8 head 26335fa788db2b6c99bd01c0e5cc4a4046305e28; compare main→PR10 ahead 66 / behind 0; no main or OD file in PR10 diff | Documentation/GitHub only; CI/product tests/local Arena runtime NOT RUN or NOT VERIFIED |


| MEMCHK-006 | 2027-01-02 | Post-merge session-resumption and live GitHub state check; main HEAD 407ba26594c3076cb26c7d7087b5cd65825550fd | PASS | Read project handoff/instruction files; fetched current main state, memory protocol, AGENTS, owner decisions and relevant Arena ledgers; verified PR #8–#11 merged and PR #2–#6 open; compared PR #2–#6 heads to current main. Corrected stale pre-merge labels on isolated branch. | Focused status/continuity check only; final PR diff/link audit pending; CI/product tests NOT RUN; Arena runtime and prior local worktrees NOT VERIFIED |

| MEMCHK-007 | 2027-01-02 | Historical pre-merge PR #14 remote state after documentation updates | PASS | At the pre-merge check, PR #14 was OPEN at head `1eaec56711d4349d570c9e5ba47a2bf196c6e2d4`; 23 commits / 13 files; no CI/check runs or commit statuses returned; link check remained 30/30 with 0 broken. PR #14 later merged as recorded in MEMCHK-008 / VER-047. | Historical GitHub/documentation snapshot only; no product tests; Arena runtime/worktrees NOT VERIFIED |

| MEMCHK-008 | 2027-01-02T16:38:20Z | PR #15 merge closeout and stale-reference detection | PASS | PR #15 MERGED/CLOSED; merge/main snapshot `af73e9cacad012cb25cf2c377b1813405a5c7b79`; PR #14 historical OPEN snapshot identified; PR #15 merge time `2027-01-02T16:38:20Z`. Repair branch started from that exact SHA. | Focused live GitHub/state-source check only; final repair diff/link audit pending; CI/product tests NOT RUN; Arena runtime/worktrees NOT VERIFIED |

| MEMCHK-009 | 2027-01-02T17:06:10Z | PR #16 merge reconciliation and PR #17 follow-up state | PASS | GitHub confirms PR #16 MERGED/CLOSED at head `3737cb0109830065a92ec3cd54aff6bacbb5eb67`, merge/main `7648181d01fcb5dca8ed9e86a721534b5eb808c8`; PR #17 remains OPEN at `707af6279aef0573c58ff45305df8a19ee6eed30`, compare ahead 5 / behind 1, mergeable=true; reviews and review threads empty. A separate continuity PR is prepared from the new main snapshot because post-merge branch commits were not part of PR #16 merge. | GitHub/documentation scope only; CI/product tests/security runtime/benchmark NOT RUN; Arena runtime NOT VERIFIED |

| MEMCHK-010 | 2027-01-02T17:15:01Z | PR #17 merge reconciliation and PR #18 current-base check | PASS | GitHub confirms PR #17 MERGED/CLOSED; merge/main `3aab4ff655b126aaaa85fda196e6063716ed53d3`; five documentation files. PR #18 remains open; its branch was created from main `7648181d01fcb5dca8ed9e86a721534b5eb808c8` and is now one commit behind due to PR #17 merge; current GitHub recheck is required before merge. | GitHub/documentation scope only; CI/product/security runtime/benchmark NOT RUN; A5 findings remain open |
