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

| MEMCHK-009 | 2027-01-02T17:19:54Z | PR #16/#17/#19/#20 merge reconciliation and main pointer | PASS | GitHub confirms PR #16 merge `7648181d01fcb5dca8ed9e86a721534b5eb808c8`, PR #17 merge `3aab4ff655b126aaaa85fda196e6063716ed53d3`, PR #19 merge `17911592147a3b01a31bc9e2a8369a01a617d6cb`, and PR #20 merge/main `c7fbb7f7e9b09cb97c865d410fe1cde172b5291f`. | GitHub/documentation only; CI/product/security runtime/benchmark NOT RUN; AF-01..AF-17 remain OPEN |
| MEMCHK-010 | 2027-01-02 | PR #18 supersession and new continuity follow-up | PASS | PR #18 was not merged and is superseded by later PR #19/#20 state closeouts; unique remaining memory-protocol/environment/handover corrections are carried into PR #21 from current main. | PR #18 closure and PR #21 must be rechecked; this does not claim the PR #21 changes are in main. |


## MEM-COMPLETE corrective audit — 2027-01-02

| Check ID | Scope | Result | Evidence / boundary |
|---|---|---|---|
| MEMCHK-011 | Main SHA and PR #21–#23 live metadata | PASS | Main c7fbb7f; #21 21 commits/10 files; #22 1/1; #23 2/1 and mergeable=false. GitHub metadata only. |
| MEMCHK-012 | PR #2–#6 comparisons against current main | PASS | #2 3/91; #3 3/92; #4 3/91; #5 1/92; #6 2/92. Graph metadata only. |
| MEMCHK-013 | PR #21 current count/head consistency | FAIL | Current compare 21 ahead / 0 behind, 10 files, HEAD b01b0087; stale current-state claim says 10 commits. Correction required. |
| MEMCHK-014 | PR #22 OD-08 exact gate fidelity | FAIL | V4 conditions/metrics and V2 exact-recovery wording incomplete. AF-07 remains OPEN. |
| MEMCHK-015 | PR #21–#23 formal review records | PASS | No formal review submissions or inline threads returned by inspected endpoints. This is absence of records, not approval. |
| MEMCHK-016 | Arena runtime and local worktree evidence | NOT VERIFIED | No current session signal or final local git status evidence. |
| MEMCHK-017 | CI/build/product/security/benchmark checks | NOT RUN | No executions in this audit. |

A complete memory closeout requires corrections to the PR #21 and #22 branches, a review-ready evidence index, and an owner decision on merges. AF-01..AF-17 and A1–A5 review/implementation work remain separate project blockers.

| MEMCHK-018 | 2027-01-02 | Recheck corrected PR #21/#22/#23 heads and mergeability | PASS | #21 c7c979f (31/0, 10 files); #22 6dc5a1e (2/0, one file); #23 ad6827d (2/0, one file); all open, mergeable=true; formal review arrays empty. | Metadata only; no approval or execution evidence. |


## تصحيح لقطة PR #21 وإعادة المزامنة — 2027-01-02 (لقطة ما قبل هذا التصحيح)

**تنبيه تاريخي:** قبل بدء هذا التصحيح الإلحاقي مباشرة، أكد GitHub أن PR #21 عند HEAD `65068adb334ad6d1f06cacbda6650e939a53fbda`، والمقارنة 32 commits ahead / 0 behind، و10 ملفات. كانت بعض سجلات هذا الفرع لا تزال تشير إلى HEAD `c7c979f2e01ccffead6c3eb3591900a6a1ac45cd` و31/0؛ هذا هو التناقض الذي عالجه هذا التصحيح. commits هذا التصحيح نفسه تغيّر HEAD وعدد commits، لذلك **لا تستخدم 65068/32 كرأس حالي بعد هذا التصحيح**؛ خذ الرأس والعدد الحاليين من GitHub metadata بعد اكتمال commits أدناه، مع الاحتفاظ بهذه اللقطة كدليل تاريخي.

- main المرجعي: `c7fbb7f7e9b09cb97c865d410fe1cde172b5291f`.
- PR #21: قبل هذا التصحيح HEAD `65068adb...`, 32/0, 10 files.
- PR #22: HEAD `6dc5a1e78d784d847a7246fa5300b332018d03d7`, 2/0, one file. Playbook now includes V2 exact-recovery and full OD-08 V4 controls; AF-07 remains OPEN pending A1 traceability and A5 re-review.
- PR #23: HEAD `6253a7f5ab61ea7d3a840f6a8c613362431e4934`, 3/0, one file. Its errata corrects stale R21/R22 review snapshots and withdraws the categorical GOV-02 violation claim.
- PR #24: HEAD `09c983632cc83e9c681c3e8928e70ae2e3e59454`, 32/0, four files. Its scope is now disjoint from PR #21; six shared continuity files were restored to base main on PR #24.
- PR #2–#6 remain OPEN / NOT MERGED; compare ahead/behind: #2 3/91; #3 3/92; #4 3/91; #5 1/92; #6 2/92.
- Formal GitHub review arrays for PR #21–#24 were empty at this recheck. Mergeability is not approval.
- main combined statuses and push workflow runs were empty. CI, Rust build, Cargo audit, product tests, runtime security, crash/concurrency, V4 benchmark = NOT RUN. Arena runtime/worktree = NOT VERIFIED.
- **GOV-02 correction:** prior context contains the owner's broad conditional instruction (2027-01-02 17:03:51Z) to review and, if worthwhile, merge, followed by a general instruction to proceed without asking. This is not per-PR named approval, but it makes the earlier categorical statement of no authorization too strong. Correct classification: AUTHORIZATION SCOPE / EVIDENCE AMBIGUITY — NOT A CONFIRMED VIOLATION. No historical merge is reverted or rewritten.


| MEMCHK-019 | 2027-01-02 | كشف وتصحيح تباين HEAD/commit count بين PR metadata وPROJECT_STATE/VERIFICATION_LOG في PR #21 | PASS (append-only correction) | حُفظت اللقطة السابقة 32/0 وHEAD 65068 كحدث تاريخي، وأضيفت ملاحظة أن batch التصحيح نفسه يغيّر HEAD؛ يلزم فحص live metadata بعد batch. | لم تُحذف لقطات 21/31 القديمة؛ لا CI أو product tests. |


| MEMCHK-020 | 2027-01-02 | إعادة فحص main وPR #21–#25 بعد تعديلات MEM-TRACE-001؛ فحص اتساق قاموس حالات التبادلات | PASS للنطاق المحدد | main `c7fbb7f7e9b09cb97c865d410fe1cde172b5291f`; #21 `358ab505606f3c70a2bd99baddfa4d321fbff13b` 42/0؛ #22 `6dc5a1e78d784d847a7246fa5300b332018d03d7` 2/0؛ #23 `c662c5d8ecb31314aea9b1e916122037f4869a0b` 4/0؛ #24 `aa911d2da2207c34764986691e52c6c342ca27d4` 38/0؛ #25 `2345817ffc993ae0cb73049fa0a04e9030e5ddb4` 9/0. تمت إضافة تعريفات الحالات المفقودة إلى وثيقة البروتوكول وإحالة سجل التبادلات إليها. | GitHub metadata وقراءة ملفات فقط؛ PR #25 mergeable=false ويحتاج تشخيصاً؛ هذا لا يثبت CI أو المنتج أو runtime أو مراجعة مستقلة؛ Arena NOT VERIFIED. |


| MEMCHK-021 | 2027-01-02T18:22:18Z | إعادة مزامنة الذاكرة بعد دمج PR #21 وPR #25 | PASS للنطاق المحدد | تحقق GitHub من PR #21 MERGED عند ab573f3 وPR #25 MERGED عند b51d2c3؛ main HEAD b51d2c3؛ #22 2/2 و#23 4/2 و#24 38/2؛ main status/workflow endpoints فارغة؛ ملفات الحالة/التاريخ/البروتوكول/السجلات قُرئت من main. | تحقق GitHub/وثائق فقط؛ لا تدقيق روابط شامل أو CI/build/product/security/benchmark؛ Arena runtime/worktrees NOT VERIFIED؛ AF-01..AF-17 OPEN. |

| MEMCHK-022 | 2027-01-02T22:02+03:00 | تدقيق تداخل فروع الذاكرة واكتمال الإغلاق | PASS للنطاق المحدد | قورنت جميع مسارات PR #26/#27؛ وُجد تداخل خمسة ملفات؛ جُمعت التغييرات غير المتعارضة على فرع واحد، مع حجز المعرفات المتكررة وعدم دمج أي فرع. | لا يثبت اكتمال السجلات التاريخية أو Arena runtime أو الاختبارات؛ PR #27 يبقى مفتوحاً ولا يدمج مستقلاً. |

### بوابة إلزامية إضافية لكل جلسة
- [ ] قارن changed-file lists لكل PR مفتوح قبل أي دمج أو تحديث ذاكرة؛ لا تسمح بملكية متزامنة للمسار نفسه دون خطة reconciliation موثقة.
- [ ] افحص تفرد Event/Prompt/Response/VER/EVD/MEMCHK IDs عبر كل الفروع المتزامنة؛ لا تكرر معرفاً حتى لو كان الوصف متشابهاً.
- [ ] حدّث PROJECT_STATE وPROJECT_HISTORY وVERIFICATION_LOG وسجلات النشاط/الأدلة معاً عند كل تغيير جوهري، واربطها بمعرف حدث واحد.
- [ ] بعد كل merge، أعد قراءة main وPR metadata؛ لا تترك الحالة الحالية معتمدة على لقطة سابقة.
- [ ] ميّز صراحة بين ذاكرة موجودة في main، وتحديث موجود في PR مفتوح، وتقرير مزامنة منفصل؛ لا تصف المقترح بأنه ذاكرة دائمة معتمدة.
