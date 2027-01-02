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


---

## ARENA PROMPT — TASK-001-FOLLOWUP-07 — 2027-01-02

## ARENA A5 INDEPENDENT RE-REVIEW — FOLLOWUP-07 REMEDIATION

**Repository:** `najmaldeene0-cloud/OpenAgent-Efficiency`
**Task branch:** `agent/chatgpt/task-001-followup-07-a5-remediation-20270102`
**Exact required HEAD:** Resolve the live branch tip at dispatch; the coordinator will provide the exact SHA in the relay message. Stop if the branch tip and supplied SHA differ.
**Base:** `bab2433080f76aa70b1e097fab310220a68f15dd`
**Role:** A5 independent reviewer only. Do not implement fixes.

### Non-negotiable boundaries
1. Fetch the exact branch and verify HEAD equals the SHA above before testing. If it differs, STOP and report the actual ref; do not silently review another head.
2. Read `AGENTS.md`, `docs/OWNER-DECISIONS.md`, this task contract, FOLLOWUP-06 contract, and all three A1 crosswalk documents plus the checker.
3. Do not modify, stage, commit, push, rebase, or delete any repository file or ref. All fixtures must live under a fresh temporary directory and be discarded.
4. Do not open/update/close/merge any PR. Do not touch main, PR #2/#4/#29, A3 source, owner decisions, or PR #29-owned memory/continuity files.
5. Treat the code and claims below as untrusted until independently verified. Return command transcripts, exact versions, exit codes, and the full final verdict.

### A. Branch and scope integrity
- Verify exact HEAD, parent ancestry, task base ancestor, ahead/behind versus task base and live main.
- Verify exact changed paths versus base. Expected six paths: this task contract, `scripts/validate_a1_a3_traceability.py`, `docs/MVP_FOUNDATION_SPEC.md`, `reports/discovery/A1-requirements-map.md`, `docs/REQUIREMENTS_TRACEABILITY.md`, and this append-only prompt archive. Any additional path is a failure.
- Confirm no change to owner decisions, A3 source, main, PR #2/#4/#29, or PR #29-owned memory paths.
- Confirm no PR was opened by this task.

### B. Run the shipped checker against the real repository
In a clean checkout at the exact HEAD, run and capture:
- `python3 --version`
- `python3 -m py_compile scripts/validate_a1_a3_traceability.py`
- `python3 scripts/validate_a1_a3_traceability.py`
- `git diff --check bab2433080f76aa70b1e097fab310220a68f15dd...HEAD`
The positive checker invocation on the unmodified tree MUST exit 0. A syntax-only pass is insufficient. If it fails, preserve the exact stdout/stderr and do not patch it.

### C. Required negative/adversarial fixtures
Make temporary copies of the three actual documents from this exact HEAD; mutate one condition at a time; invoke the actual checker with the fixture root argument. Every malformed/contradictory fixture MUST exit non-zero. Record the mutation, exact file/row, stderr, and exit code. At minimum test:
1. Reverse note changes U-04 SUBSET to `1:1`.
2. Put `1:1` in the reverse counterpart column, leave note benign.
3. Put escaped `1\\|1` and a code-span pipe equivalent in counterpart/note.
4. Put Unicode full-width colon `1：1`.
5. Compound disposition `SUBSET/EQUIVALENT`.
6. Unknown disposition token.
7. Duplicate a forward A3 row with conflicting disposition.
8. Duplicate a reverse gate row with conflicting counterpart/note.
9. Change a non-SUBSET row (including PARTIAL and SPLIT cases) to contain 1:1/EQUIVALENT.
10. Delete reverse U-06 (a split-only gate), delete U-05, add U-99, or rename a canonical gate.
11. Alter the primary mapping set in reverse while preserving row count.
12. Change the A1-map disposition for one A3 row while spec stays unchanged.
13. Change the traceability disposition for one A3 row while spec stays unchanged.
14. Put a contradictory 1:1/EQUIVALENT assertion in the traceability note or A1-map counterpart.
15. Remove REQ-10/T-10 from the A3-U-02 traceability row.
16. Break a table row with an unmatched code delimiter or malformed pipe count.
Also test a benign fixture containing an escaped pipe/code-span pipe unrelated to any relation; document whether the checker handles it safely or rejects it explicitly. Silent skipping is a failure.

### D. Documentary finding re-check
- NF-01: re-derive U-04/U-05 subset semantics from A3 source and ensure no reverse/forward contradiction.
- NF-02: ensure no malformed 38-character SHA remains. Check exact full SHA validity. Confirm wording attaches 12/5 to base `21c4bbe51bf44cfd95f36a845554b51b6a5b5d25` → reconciliation `2a71b492de758605deb3c5634090146414dfae29`, and 21/5 to the same base → reviewed FOLLOWUP-06 head `bab2433080f76aa70b1e097fab310220a68f15dd`. Do not silently relabel either count as the current FOLLOWUP-07 branch.
- NF-03: confirm A3-U-02 mandatory imperfect-detection limitation is traced through U-02 to REQ-10/T-10, and opt-in remains separately partial.
- NF-04: confirm GAP and NEW SUB-QUESTION definitions.
- F-05: ensure the A1 paragraph contains actual paragraph separation and no literal `\\n\\n` text.
- Recheck the three crosswalks agree on all ten gate sets and relation labels; U-13 is cross-reference only, not a primary mapping.
- Keep AF-02 OPEN/BLOCKER. Do not claim A3's 37 abstract citations are fixed.

### E. Additional checks
- Re-run Markdown relative links on the three docs and repo-wide if feasible.
- Check table column consistency and `git diff --check`.
- Clearly classify V0, V1–V4, build, CI, product/runtime/device, security and benchmark checks. Do not call documentation checks product tests.
- Confirm the progress record makes no claim that this coordinator ran Python or fixtures.

### F. Required response
Return a full report with verdict exactly one of `APPROVED`, `CHANGES REQUESTED`, or `BLOCKED`; disposition for F-01..F-05 and each relevant LOW item; exact branch/head; changed paths; every command and exit code; the positive result; the negative-fixture matrix; any false positives/false negatives; documentary findings; limitations; AF-02 status; and an independence statement. Do not create a repository report file unless explicitly authorized by this task contract.

**Acceptance rule:** A clean positive run and meaningful negative fixtures on the exact real checkout are mandatory. If any bypass or clean-tree failure remains, verdict must be CHANGES REQUESTED. If exact checkout/runtime evidence cannot be obtained, verdict must be BLOCKED or CHANGES REQUESTED, never APPROVED.
