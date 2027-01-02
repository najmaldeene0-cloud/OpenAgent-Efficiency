# نظام ذاكرة المشروع — OpenAgent-Efficiency

**الحالة:** معتمد في `main` بعد دمج PR #8؛ آخر رأس `main` تم التحقق منه في سجل هذه المراجعة هو `b51d2c319e528867600d1e87615f876406a7e31d` بتاريخ 2027-01-02T18:22:18Z (دمج PR #25). يجب إعادة فحص الرأس عند كل جلسة؛ لا تُعامل هذه القيمة كحالة حية دائمة.
**النطاق:** توثيق وحوكمة فقط؛ لا يغير Stage 1 ولا يضيف وظيفة للمنتج أو يبدل OD-01..OD-10.

## مصدر الحقيقة وترتيب السلطة
GitHub main هو مصدر الحقيقة للحالة المقبولة بعد الدمج. قبل الدمج، محتوى PR مقترح فقط. قرارات المالك الحالية أعلى سلطة؛ ثم AGENTS.md؛ ثم المواصفات المعتمدة؛ ثم وثائق main؛ ثم PRs والتقارير المفتوحة كمقترحات/أدلة لا كقرارات. ذاكرة ChatGPT والمحادثات أدوات مساعدة وليست بديلاً عن Git.

## خريطة ذاكرة المشروع
- docs/PROJECT_STATE.md: الحالة الحالية والخطوة التالية.
- docs/PROJECT_HISTORY.md: سجل زمني تراكمي.
- docs/DECISION_LOG.md: فهرس القرارات ومصدرها.
- docs/ISSUES_SOLUTIONS.md: المشكلات والحلول والأدلة.
- docs/EXECUTION_PLAN.md: التسلسل والاعتماديات.
- docs/VERIFICATION_LOG.md: أدلة V0–V4.
- docs/PROJECT_MEMORY_SYSTEM.md: البروتوكول.
- reports/arena-operations/: سجل الوكلاء والمهام والنشاط والتكامل والتسليم والتقارير والإخفاقات.
- reports/arena-operations/agents/A1..A5/PROFILE.md: ملف الدور وسجل موجز لكل وكيل.

## مبدأ التسجيل المستمر — إلزامي
مع مرور العمل، سجّل كل حدث جوهري يغيّر حالة المشروع أو فهمه أو مخاطرِه، وليس الإنجازات فقط:
- إسناد المهام، تعليمات Arena، بداية الجلسة ونهايتها، تغيير الهدف أو النطاق.
- كل commit وPR وملف تغير وسبب التغيير.
- الاكتشافات والقرارات والافتراضات والأسئلة المفتوحة.
- الأخطاء، الإخفاقات، السبب الجذري، الإصلاحات، التراجع والانحدارات.
- الأوامر والاختبارات ونتائجها والبيئة والإصدارات وexit codes.
- تقارير Arena وملاحظات المراجعة وطلبات التغيير والتسليم والاستلام.
- الاعتماديات والمخاطر والتعارضات والانتظار والتوقف وإعادة الفتح.
- ما لم يتم فعله ولماذا، وما يحتاج قرار المالك، ومن يملك الخطوة التالية.

لا تسجل كل رسالة دردشة حرفياً؛ سجّل الأحداث والحقائق والقرارات والأدلة التي تؤثر في العمل. اربط التفاصيل بمصادرها، ولا تحفظ أسراراً أو بيانات حساسة خاماً.

## بداية كل جلسة
1. اقرأ README.md وAGENTS.md وdocs/PROJECT_STATE.md وهذا الملف.
2. اقرأ قرارات المالك والمواصفات وعقد المهمة.
3. تحقق من رأس main وحالة PRs والفروع ذات الصلة مباشرة من GitHub.
4. اقرأ آخر أحداث السجل وسجلات Arena المتأثرة.
5. لخّص المرحلة والخطوة وآخر حدث وسبب التوقف والعوائق والخطوة التالية.
6. إذا تعارضت الحالة مع GitHub أو قرار المالك، توقف وسجل التعارض؛ لا تخمّن.

## أثناء العمل
- مهمة واحدة وفرع واحد وPR واحد مع ملكية حصرية للملفات وفق OD-10.
- لا تعدل خارج allowlist؛ ولا تكتب على main.
- سجّل الفرع الفعلي حتى إذا خالف النمط؛ افصل هوية الدور عن جلسة Arena والفرع.
- اربط الادعاءات بـcommit أو PR أو ملف أو أمر ونتيجة.
- افصل الاقتراح عن التنفيذ والاختبار والمراجعة والدمج.
- لا تعتبر وصف Arena دليلاً كافياً إذا أمكن فحص GitHub أو الملف أو الأمر مباشرة.

## إغلاق الجلسة
1. أضف الأحداث الجوهرية إلى PROJECT_HISTORY وARENA_ACTIVITY_LOG.
2. حدّث سجلات المهام والتقارير والتكامل والإخفاقات والملف الشخصي المتأثر فقط.
3. حدّث PROJECT_STATE بالخطوة التالية الدقيقة والعوائق والتاريخ ورأس main المتحقق، وزد STATE_VERSION بمقدار 0.1.
4. حدّث VERIFICATION_LOG بنتائج الفحوص المنفذة فقط.
5. اذكر الملفات والcommits والPR والحالة الحقيقية.
6. لا تدّعِ حفظاً دائماً معتمداً قبل الدمج في main؛ قل بوضوح: محلي/commit/PR مفتوح/مدمج.

## نزاهة الأدلة والحالات
- الحالات: PASS / FAIL / BLOCKED / NOT RUN؛ وحالات المهام: OPEN / IN PROGRESS / READY FOR REVIEW / CHANGES REQUESTED / COMPLETE / PAUSED.
- لا تختلق تواريخ أو فروعاً أو جلسات أو اختبارات أو أسباباً جذرية.
- PR مفتوح لا يعني مدمجاً؛ التقرير المرسل لا يعني مقبولاً؛ خطة الاختبار لا تعني تنفيذ اختبار.
- لا تغلق مشكلة بمجرد اقتراح حل؛ يلزم commit ودليل تحقق ومراجعة مناسبة.
- لا تحذف إخفاقاً تاريخياً؛ أضف تصحيحاً مؤرخاً.
- عند غياب المعلومة اكتب UNKNOWN أو NOT VERIFIED.

## حدود الاستمرارية
النظام لا يقرأ أو يكتب تلقائياً في الخلفية. يجب قراءة الملفات في بداية كل جلسة وتحديثها عند تغير الحالة. لا يوجد ضمان تسجيل حدث لم يُبلّغ به المنسق أو لم يظهر في مصادر المشروع؛ اطلب تقرير التسليم عند انتهاء كل جلسة Arena. إذا تعذر الوصول إلى GitHub أو الملفات، صرّح بذلك ولا تدّعِ المزامنة.

## معيار الاعتماد والتشغيل — سجل تاريخي حتى PR #20 (تجاوزته تحديثات الدمج اللاحقة)
- **الاعتماد في Git:** تحقق بدمج PR #8 في `main` عبر `cdc62a99a0f3a35ffd65fcd578f19c02a0c3a936`، بعد دمج PR #10 في فرع PR #8 عبر `c83faffd7d906f67bace5a6b6743c2c46ddf33f9`. سُجلت الحالة اللاحقة في PR #11، ثم سجل PR #14 وPR #15 وPR #16 وPR #17 وPR #19 وPR #20 تحديثات الاستمرارية؛ آخر رأس تم التحقق منه في هذه اللقطة هو `c7fbb7f7e9b09cb97c865d410fe1cde172b5291f`.
- **التحقق الوثائقي:** فحوص النطاق الأصلي موثقة في VER-022..VER-041 وMEMCHK-002..MEMCHK-005؛ حدودها وثائقية/GitHub فقط ولا تثبت CI أو اختبارات المنتج أو استقلالية المراجعين.
- **استخدام الاستئناف:** أُجري استئناف لاحق بعد الدمج في جلسة 2027-01-02 بقراءة ملفات المشروع والتحقق الحي من GitHub ومقارنة الحالة المسجلة بالمراجع. هذا يثبت استخدام البروتوكول في هذه الجلسة، ولا يثبت استعادة جلسات Arena أو وجود تسجيل خلفي.
- الدمج في `main` يظل بقرار المالك وحده؛ لا يمنح هذا البروتوكول صلاحية دمج تلقائي.


## طبقة التعليمات والجلسات والأدلة — إضافة MEM-001

تُستخدم الملفات التالية لمنع فقدان سياق التعليمات أو الخلط بين حالة GitHub وحالة بيئة Arena:
- reports/arena-operations/ARENA_PROMPT_ARCHIVE.md: سجل التعليمات الحرفية والملخصات المعلّمة ومصدر كل منها.
- reports/arena-operations/ARENA_ENVIRONMENT_LOG.md: سجل الجلسات والبيئات والفروع وحالة العمل المنشور/المحلي.
- reports/arena-operations/templates/ARENA_SESSION_REPORT.md: تقرير إلزامي عند انتهاء كل جلسة، بما فيها الفاشلة أو المحجوبة.
- reports/arena-operations/ARENA_EVIDENCE_INDEX.md: فهرس الادعاءات وأدلتها وحدود التحقق.

### سياسة حفظ التعليمات
- النص الحرفي لا يُسجّل إلا إذا كان متاحاً فعلاً من المصدر؛ وإلا يسجّل SUMMARY مع مرجع.
- تحفظ تعديلات النطاق والتصحيحات كمدخلات متتابعة، ولا تستبدل التعليمات السابقة.
- لا يُعاد بناء prompts التاريخية بالتخمين، ولا تعتبر أوصاف PR نصوصاً حرفية للتعليمات الأصلية.
- كل مدخل يربط Prompt ID بالمهمة والدور والجلسة والفرع ونتيجة العمل إن توفرت.

### سياسة بيئة Arena
- حالة PR المنشور لا تثبت أن جلسة Arena ما زالت تعمل، ولا تثبت خلو مساحة العمل المحلية من تعديلات غير منشورة.
- لا تُعلن جلسة RUNNING دون دليل حي وتوقيت فحص من بيئة Arena نفسها.
- سجّل حالات LOCAL ONLY / COMMITTED LOCAL / PUSHED BRANCH / PR OPEN / MERGED منفصلة.
- اطلب تقرير الجلسة عند الإغلاق؛ إذا لم يصل التقرير، سجّل أن الحالة غير متحققة ولا تملأ الفراغ من وصف PR وحده.

### سياسة الأدلة
- كل ادعاء جوهري يجب أن يشير إلى commit أو PR أو ملف محدد أو أمر ونتيجته.
- تقارير Arena دليل على ما أبلغ به الوكيل، وليست تحققاً مستقلاً تلقائياً.
- لا تعتبر push دليلاً على merge، ولا وجود commit دليلاً على نظافة worktree، ولا خطة اختبار دليلاً على تشغيل اختبار.
- يحدّث فهرس الأدلة فقط بعد مشاهدة المرجع، ويذكر حدود ما يثبته.


## بوابة منع التعارض وسلامة الذاكرة والمراجعة
- قبل إسناد أي مهمة جديدة، افحص سجل المهام والتكامل وملكية الملفات وPRs المفتوحة. ارفض أو أوقف أي مهمة تتداخل في allowlist أو تعتمد على PR غير مدمج دون عقد تكامل معتمد.
- سجّل المراجع المستقل والcommit الدقيق في reports/arena-operations/ARENA_REVIEW_LEDGER.md. مراجعة المنفذ لنفسه self-check وليست مراجعة مستقلة.
- اتبع docs/MEMORY_INTEGRITY_CHECKLIST.md عند بدء الجلسة وإغلاقها والفحوص الدورية. لا تسجل PASS إلا بعد تنفيذ الفحص وتحديد نطاقه وحدوده.
- سجل الإصلاحات والتراجعات في سجل الإخفاقات مع السبب والأدلة واختبار الانحدار؛ لا تستبدل التاريخ ولا تغلق issue بناء على اقتراح فقط.
- PROJECT_STATE وسجل المهام هما لوحة الحالة المختصرة؛ التفاصيل في السجلات المتخصصة، ويجب أن تتطابق مراجعها مع GitHub.

## قاعدة لقطة الرأس والتحقق اللاحق
قيمة SHA في PROJECT_STATE هي آخر رأس main تم التحقق منه عند وقت الفحص المسجل، وليست قيمة يمكن توقعها بعد دمج PR مفتوح. بعد كل دمج، أعد قراءة رأس main من GitHub، وسجّل وقت الفحص وSHA في حدث جديد. لا تحدّثها تخميناً ولا تترك عبارة «الحالي» مرتبطة بلقطة تاريخية.


تحديث 2027-01-02: PR #20 مدمج في main عند `c7fbb7f7e9b09cb97c865d410fe1cde172b5291f`؛ PR #18 أُغلق دون دمج بوصفه متقادماً، وتُسجل المتابعة الحالية في PR #21. يجب إعادة التحقق من main في بداية كل جلسة وعدم اعتماد أي SHA محفوظ على أنه حيّ.


## MEM-COMPLETE audit update — لقطة تاريخية قبل دمج PR #21 وPR #25 (2027-01-02؛ تجاوزتها التحديثات اللاحقة)
The current memory closeout is not complete merely because its documents exist. For each session, preserve separate facts for role, task, Arena session ID, environment, branch, base/head SHA, local worktree status, push/PR state, and runtime liveness. If a source does not expose a value, record UNKNOWN / NOT VERIFIED. Do not infer live Arena execution from a GitHub branch or PR.

The latest GitHub evidence snapshot is main `c7fbb7f7e9b09cb97c865d410fe1cde172b5291f`; PR #21 is 21 commits ahead / 10 changed files (current HEAD `b01b0087e48ca6b8f5fca7d052e6a9041009bf9e)); PR #22 is 1 commit ahead / 1 file and requires OD-08 corrections; PR #23 is 2 commits ahead / 1 file with mergeability false. These are point-in-time values and must be rechecked before future work.

A memory audit may be marked PASS only for the exact documentation/GitHub checks executed. It cannot close AF-01..AF-17, approve unmerged A1–A5 reports, certify product security, or establish tests/build/benchmark/runtime that were not run. The project owner alone authorizes merges; the coordinator must stop at review-ready PRs.


**Latest recheck correction — historical pre-merge snapshot (2027-01-02; superseded by the later post-merge section):** PR #21 is at HEAD `c7c979f2e01ccffead6c3eb3591900a6a1ac45cd`, 31 commits ahead / 0 behind and 10 changed files; PR #22 is at HEAD `6dc5a1e78d784d847a7246fa5300b332018d03d7`, 2 commits ahead / 0 behind and one changed file; PR #23 is at HEAD `ad6827de49779cbba3c2399f044880871d67cc17`, 2 commits ahead / 0 behind and one changed file. All three are OPEN and currently mergeable=true. Empty formal-review endpoints mean no formal approval is recorded. Recheck these values at next session start.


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


**قاعدة تصحيح:** لقطات metadata التي تسبق commits تعديل الفرع يجب وسمها تاريخياً؛ لا يمكن أن يحتوي الملف على HEAD النهائي لفرعه إذا كان تعديل الملف نفسه سيغيّر ذلك HEAD. بعد أي batch تحديث، أعد قراءة PR metadata وسجلها في وصف PR أو سجل منفصل دون إعادة كتابة اللقطة السابقة.


## لقطة تاريخية قبل دمج PR #21 وPR #25 — تحديث MEM-TRACE-001 (2027-01-02؛ لم تعد تصف الحالة الحالية)
أُعيد التحقق من رأس main ومن PR #21–#25 قبل متابعة السجلات. PR #21 و#22 و#23 و#24 و#25 كلها مقترحات مفتوحة وليست ذاكرة معتمدة في main. PR #25 أضاف طبقة التتبع؛ جرى تصحيح قاموس حالاته في فرعه نفسه، لكن GitHub أعاد mergeable=false عند آخر فحص، لذا يلزم فحص diff وحالة التعارض قبل طلب المراجعة أو الدمج. لا تعتبر سجلات PR المفتوحة نافذة على main. لم تُثبت هذه الجلسة أي التقاط خلفي تلقائي أو نشاط Arena حي.


## تحديث الاستئناف بعد دمج PR #21 وPR #25 — 2027-01-02

- تم اعتماد تصحيحات MEM-002 وسجلات MEM-TRACE-001 في main؛ رأس main المتحقق منه هو `b51d2c319e528867600d1e87615f876406a7e31d`.
- PR #21 وPR #25 حالتهما MERGED/CLOSED، ولا يجوز أن تستمر أي فقرة حالة حالية في وصفهما بأنهما مفتوحتان؛ اللقطات القديمة تبقى تاريخية فقط.
- PR #22/#23/#24 ما زالت OPEN، وكلها متأخرة عن main الجديد بمقدار commitين. لا rebase أو force-push تلقائياً؛ يجب فحص التعارضات وملكية الملفات قبل أي تحديث.
- أصبحت سجلات المحادثة/التعليمات/التبادلات جزءاً من main، لكنها لا تستطيع استرجاع نصوص Arena التاريخية أو توقيتات الإرسال/الاستلام المفقودة. UNKNOWN يظل كما هو حتى يقدم المالك أو Arena دليلاً.
- لا توجد آلية تسجيل خلفية تلقائية. يستمر المنسق في تحديث السجلات عند كل جلسة، ويقدم المالك أوقات الإرسال/ردود Arena التي لا يمكن للمنسق رؤيتها مباشرة.
- AF-01..AF-17 تبقى OPEN؛ الاختبارات التنفيذية وArena runtime لم تُنفذ/لم تُتحقق.


## إصلاحات نزاهة الذاكرة متعددة الفروع
- لا يُسمح بتحديث ملفات الحالة والسجلات المشتركة من PRs متوازية دون مقارنة changed-file lists أولاً.
- إذا تداخلت PRs، تُدمج التغييرات غير المتعارضة في فرع تكامل واحد، وتُحفظ الأحداث والمعرفات الفريدة فقط؛ لا تدمج النسخ المتداخلة مستقلة.
- بعد كل دمج، يجب تحديث PROJECT_STATE ورأس main وملخص PRs المفتوحة، ثم مراجعة جميع السجلات المرتبطة. تقرير المزامنة لا يعوّض تحديث الملفات المرجعية.
- لا يكتمل إغلاق الجلسة بمجرد وجود سجل الحدث؛ يجب ربط الحدث بالتاريخ والنشاط والحالة والتحقق والأدلة والتسليم عند انطباقها.
- هذه الآلية لا تنشئ التقاطاً خلفياً تلقائياً؛ الرسائل أو جلسات Arena التي لم تُقدّم للمنسق تظل غير قابلة للاستعادة وتُسجل UNKNOWN.
