# TASK-002 — Repository and Ecosystem Audit (A2)

- Agent: A2 — Ecosystem Auditor
- Date checked: **2027-01-01** (all primary-source URLs below were fetched on this date unless noted)
- Scope: `TASKS/TASK-002-ecosystem-audit.md` — discovery only; no product code, no benchmarks, no implementation
- Label convention: **[FACT]** = directly observed in this repository or a fetched primary source; **[INFERENCE]** = reasoned conclusion from facts, not measured; **[RECOMMENDATION]** = proposal requiring owner approval; **[UNVERIFIED]** = claim from secondary search results only.
- Verification level: **V0 only** (links usable, dates stated, evidence attached to major claims). **No implementation, runtime, latency, or performance claims are made or tested.**

---

## 1. Actual repository inventory and implementation status

**[FACT]** Verified locally with `ls -R`, `git log`, `git status`, `git diff --stat`, `find`, and `wc` in `/home/user/OpenAgent-Efficiency` on 2027-01-01:

| Item | Observed state |
| --- | --- |
| Branch / HEAD | `arena/de1684f5-openagent-efficiency`, HEAD `715eec9` ("Merge PR #1"), working tree clean before this task |
| Commit history | Single commit `715eec9`; 19 files, 855 insertions; ~719 lines of text total |
| Product source code | **None.** No `src/`, no package manifest, no tests, no installable artifact |
| Existing directories/files | `AGENTS.md`, `README.md`, `CONTRIBUTING.md`, `docs/` (10 planning documents), `TASKS/`, `.github/` templates/workflows |
| `reports/` | Did not exist before this task; created only for the A2-designated deliverable |
| Stage | **Stage 0 — Discovery** per `docs/MVP_ROADMAP.md`; planning docs only |
| Intended license | Apache-2.0 provisional (`README.md`, `CONTRIBUTING.md`, `docs/LICENSE_REVIEW.md`) |
| MVP definition in docs | Local capture → full original storage → deterministic structured reversible summary → targeted retrieval; no savings percentage promised (`docs/PROJECT_VISION.md`, `docs/ARCHITECTURE.md`) |
| Quality/security defaults | `docs/BENCHMARK_PLAN.md` (end-to-end cost/quality/caching gates), `docs/SECURITY.md` (local-first, privacy defaults), `docs/LICENSE_REVIEW.md` (license checklist) |

**[FACT]** `docs/REPOSITORY_AUDIT.md` and `docs/FEATURE_MATRIX.md` list candidate leads (including several of the repositories audited below); this report is the first evidence-backed investigation of those leads.

**[INFERENCE]** Because no code exists, every candidate below is assessed as a *design/reference input* only; no integration, dependency, or compatibility commitment is justified at V0.

### Instruction discrepancies found (stopped, not guessed)

1. **[FACT]** User message and playbook reference `docs/ARENA_PLAYBOOK.md`; that file does not exist. The actual file is `docs/ARENA_TEAM_PLAYBOOK.md`. **[FACT]** I stopped the ambiguous path lookup, verified the actual file, and used it. **Owner decision needed:** confirm whether to rename/alias the doc for future agents.
2. **[FACT]** `docs/ARENA_TEAM_PLAYBOOK.md` prescribes branch `agent/a2/task-002-ecosystem-audit` for A2, while the active branch for this session is `arena/de1684f5-openagent-efficiency` branched from `agent/a2/task-002-ecosystem-audit` at `715eec9`. Per session rules, all work stays on the current branch. **Owner decision needed:** confirm branch naming convention for future tasks.
3. **[FACT]** Allowed write path is `reports/discovery/A2-ecosystem-audit.md` only. No other agent-owned file, `main`, workflow, or settings file was touched.

---

## 2. Candidate selection and evidence register

Selection criterion **[INFERENCE]**: genuine relevance to the MVP's four capabilities — (a) local capture of tool outputs, (b) durable full-original storage and reversibility, (c) deterministic structured summary, (d) targeted retrieval and measurable cost/quality trade-off. Adjacent categories (prompt guidance, MCP protocol, model routing, on-device inference) are included only where they inform an explicit design decision, and are labelled as such.

### 2.1 `mhsenam/claude-codex-token-saver` — Highest relevance (verified MIT)

- **Primary sources:** [Repository](https://github.com/mhsenam/claude-codex-token-saver) · [LICENSE](https://github.com/mhsenam/claude-codex-token-saver/blob/main/LICENSE) · [package.json](https://raw.githubusercontent.com/mhsenam/claude-codex-token-saver/main/package.json)
- **Exact license:** **MIT** (`LICENSE`; `package.json` `"license": "MIT"`). License obligations: include copyright + permission notice in copies/substantial portions; provided "AS IS" without warranty.
- **Date checked:** 2027-01-01
- **[FACT] Evidence:** v0.5.0 (`package.json`, latest commit `7661c80`, 2026-11-14); TypeScript/Node (`"node": ">=22"`); runtime dependencies `@modelcontextprotocol/sdk ^1.25.3`, `zod ^4.3.6`; dev dependencies `esbuild`, `tsx`, `typescript`; workspaces `packages/*`. README describes deterministic, recoverable local tool-output compaction plus a universal MCP server, with host integrations for Claude Code, Codex, opencode, Qoder, and GitHub Copilot CLI. Full-output recovery by line range (`output_slice`), local output retention (24h default), `TOKEN_SAVER_*` configuration, `stats` tool, compact preview format, and an explicit warning against stacking with RTK. README reports ~93–95% byte reduction on fixtures using **bytes/4 token estimates, not billing measurements**.
- **Confidence:** **High** for license, architecture, dependencies, and claim methodology (primary manifests + README). **Medium** for maintenance depth (only latest commit date checked).

### 2.2 `rtk-ai/rtk` — High relevance, **critical license constraint** (dual license)

- **Primary sources:** [Repository](https://github.com/rtk-ai/rtk) · [Root LICENSE](https://github.com/rtk-ai/rtk/blob/develop/LICENSE) · [engine/LICENSE](https://github.com/rtk-ai/rtk/blob/develop/engine/LICENSE) · [Cargo.toml](https://github.com/rtk-ai/rtk/blob/develop/Cargo.toml)
- **Exact licenses:** `rtk` CLI crate **Apache-2.0**; `rtk-engine` **BUSL-1.1** (`engine/LICENSE`, Licensor RTK AI Labs, Change Date **2030-09-09**, Change License Apache-2.0). Additional Use Grant: production use without charge *including as a component of the `rtk` CLI binary and `rtk-proxy` daemon distributed by RTK AI Labs*, but **not** offering the Licensed Work or a derivative to third parties as a paid or hosted product/service. Separate `rtk-proxy` binary is BUSL-1.1. `rtk-oss` / `--no-default-features` provides an Apache-only build path without the BUSL engine.
- **Date checked:** 2027-01-01
- **[FACT] Evidence:** v0.49.0, Rust 1.91, `unsafe_code = "deny"`, single Rust binary CLI with 100+ command filters, hook-based command rewriting, `rtk bypass` for raw output, `rtk gain` SQLite savings tracking with **bytes/4 estimates**, fail-open fallback to raw output on filter failure, exit-code passthrough. Built-in `Read`/`Grep`/`Glob` pass through untouched by default; optional pipelines can rewrite commands and send content to declared models; `rtk pipeline add github:user/repo` installs shared pipelines. README claims 60–90% reduction on common dev commands; RTK Pro is a separate commercial team control layer (gateway, budgets, masking, policies, audit log; free up to 20 people per README). Active as of 2027-01-01.
- **Confidence:** **High** for dual-license terms and architecture (primary LICENSE/Cargo.toml/README). **Medium** for exact build behaviour of `rtk-oss` (flags observed in manifest/docs, not compiled or tested).
- **[INFERENCE] License implication:** Treating "RTK is Apache-2.0" as a blanket statement is **false**. Any reuse of the default shipped binary or `rtk-engine` inside a product that might later be offered as a paid/hosted service is blocked by BUSL-1.1 unless a commercial license is obtained or the Apache-only build path is used. Obligations must be reviewed by the owner/legal before any dependency decision.

### 2.3 `ppgranger/token-saver` — High relevance (verified Apache-2.0)

- **Primary sources:** [Repository](https://github.com/ppgranger/token-saver) · [LICENSE](https://github.com/ppgranger/token-saver/blob/main/LICENSE) · [pyproject.toml](https://github.com/ppgranger/token-saver/blob/main/pyproject.toml)
- **Exact license:** **Apache-2.0** (`LICENSE`). Obligations include preserving copyright/license/NOTICE, stating modifications, patent-grant/termination terms, and attribution — do not assume "permissive = no obligations".
- **Date checked:** 2027-01-01
- **[FACT] Evidence:** Python `>=3.10`, zero runtime dependencies in `pyproject.toml` (`setuptools>=64` build backend; dev extras only). `CompressionEngine` chain with 36 format-specific processors, `PreToolUse` rewrite via `wrap.py`, v4 Context Recall / Delta / read-only MCP server. README states no network calls in the compression path, CI ratchet (`tests/compression_baselines.json`, `tests/test_compression_ratchet.py`) that fails builds if compression regresses, deliberate **0%** compression on dense/error-critical commands (`cat large_file.py`, `git status -s`, `tsc` with 7 type errors), and explicitly states: *"Whether this improves task completion, response time, or billing needs measurement in the agent workflow that uses it."* README reports 60–99% output reductions on curated fixtures and a corrected ~60 ms overhead figure; does not intercept Claude Code's `Read` tool. Active 2026-12-24. Listed in Anthropic's community marketplace per README.
- **Confidence:** **High** for license, dependencies, design, and measurement caveats (primary sources). **Medium** for runtime overhead figures (vendor README, not independently benchmarked).

### 2.4 `yildizib/claude-code-token-saver-plugin` — High conceptual relevance, **archived** (verified MIT)

- **Primary sources:** [Repository](https://github.com/yildizib/claude-code-token-saver-plugin) · [LICENSE](https://github.com/yildizib/claude-code-token-saver-plugin/blob/main/LICENSE)
- **Exact license:** **MIT**. Obligations: include copyright + permission notice in copies/substantial portions.
- **Date checked:** 2027-01-01
- **[FACT] Evidence:** Owner-archived **2026-12-21** (read-only). Zero dependencies, Node.js 18+. Conservative, recoverable savings: `PreToolUse(Read)` redundant-read guard; `PostToolUse(Bash)` truncation above 12,000 chars keeping head/tail plus **full output saved to disk** and an explicit marker with omitted size/path/error lines; lossless JSON minify and log folding; repeat-output dedup; delta/changed-lines-only reads; periodic context budget warnings. Safety properties: fail-open (any error → exit 0, no output), `log.jsonl` audit log with net savings after read-backs, `TOKEN_SAVER_DISABLE=1` kill switch, no LLM summarization, no silent command rewriting, no modification of `Read`/`Grep`/MCP output. Explicitly notes hooks **cannot retroactively shrink older tool results**. Includes optional `turn.complete` auto-compact mod at 70% context fill, described as lossy and prompt-cache-breaking.
- **Confidence:** **High** for license, archived status, and documented design (primary sources). **Not maintained** → not a viable dependency.

### 2.5 `faizanOckto/claude-token-skills` — Medium relevance (guidance-only, verified MIT)

- **Primary sources:** [Repository](https://github.com/faizanOckto/claude-token-skills) · [LICENSE](https://github.com/faizanOckto/claude-token-skills/blob/main/LICENSE)
- **Exact license:** **MIT**. Obligations: preserve copyright + permission notice.
- **Date checked:** 2027-01-01
- **[FACT] Evidence:** Two Claude Code `SKILL.md` skills (`context-efficiency`, `delegate-reading`) that change agent *behaviour* rather than intercepting tool output; README reports a measured A/B of 38 runs with −55% cost, −48% context, worst-case −94%; updated 2026-11.
- **[INFERENCE]** Small sample, single harness, and (per earlier search context) 2026-era models make the numbers directional, not a generalizable baseline for our product.
- **Confidence:** **High** for license and content type. **Medium** for benchmark validity (vendor-reported, methodology not independently replicated).

### 2.6 `gitstq/TokenSaver` — Medium relevance (simple CLI, verified MIT)

- **Primary sources:** [Repository](https://github.com/gitstq/TokenSaver) · [LICENSE](https://github.com/gitstq/TokenSaver/blob/main/LICENSE)
- **Exact license:** **MIT**. Obligations: preserve copyright + permission notice.
- **Date checked:** 2027-01-01
- **[FACT] Evidence:** Zero-dependency Python 3.8+, four strategies (`smart`, `truncate`, `aggregate`, `dedup`), 35+ command profiles, shell hook, `tokensaver stats`, cross-platform; single initial commit **2026-05-10**, 23 tests. README claims <10 ms overhead and 75–87% savings on example commands. Name collision with other "TokenSaver" projects; not an MCP/agent-hook integration.
- **Confidence:** **High** for license, feature set, and commit recency; **Low** for maintenance sustainability (single commit) and advertised savings (vendor examples only).

### 2.7 `HermeticOrmus/token-optimization-skills` — Low/medium relevance (configuration guidance, verified MIT)

- **Primary source:** [Repository](https://github.com/HermeticOrmus/token-optimization-skills) · [LICENSE](https://github.com/HermeticOrmus/token-optimization-skills/blob/main/LICENSE)
- **Exact license:** **MIT**. Obligations: preserve copyright + permission notice.
- **Date checked:** 2027-01-01
- **[FACT] Evidence:** `CLAUDE.md`-style guidance on Claude Code environment knobs (`CLAUDE_AUTOCOMPACT_PCT_OVERRIDE=70`, `MAX_THINKING_TOKENS=16000`); plugin manifest added 2026-12-25. No capture/storage/retrieval machinery.
- **Confidence:** **High** for license and content type; **Medium** for ongoing maintenance.

### 2.8 Adjacent / out-of-core-scope references

| Project | Primary source & exact license | Date | Evidence & relevance | Confidence |
| --- | --- | --- | --- | --- |
| `anthropics/skills` | [Repo](https://github.com/anthropics/skills), [LICENSE](https://github.com/anthropics/skills/blob/main/LICENSE) (Apache-2.0), [THIRD_PARTY_NOTICES.md](https://raw.githubusercontent.com/anthropics/skills/main/THIRD_PARTY_NOTICES.md) (BSD-2-Clause: imageio/imageio-ffmpeg; GPL-3.0: FFmpeg 7.0.2) | 2027-01-01 | Agent Skills format reference, **not** a token-saver tool. **[FACT]** Third-party notices include GPL-3.0 components → repository-level license check alone is insufficient for dependency review. | High |
| `modelcontextprotocol/modelcontextprotocol` | [Repo](https://github.com/modelcontextprotocol/modelcontextprotocol), [LICENSE](https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/LICENSE) (**Apache-2.0**, transitioned from MIT; docs CC-BY-4.0) | 2027-01-01 | MCP specification (JSON-RPC 2.0; tools/resources/prompts). Relevant only if we expose a retrieval/control surface as an MCP server. | High |
| `BerriAI/litellm` | [Repo](https://github.com/BerriAI/litellm), [LICENSE](https://raw.githubusercontent.com/BerriAI/litellm/main/LICENSE) (**MIT** outside `litellm/enterprise/`; enterprise directory has a separate paid license) | 2027-01-01 | Model-routing gateway (100+ providers, load balancing, cost tracking), **not** tool-output compaction. **[FACT]** License file carves out `litellm/enterprise/`. **[UNVERIFIED]** Secondary web results reported supply-chain compromises in Mar 2026 (PyPI) and Oct 2026 (release infra/Docker); not confirmed against primary advisories here. | High (license/scope); Low (incident details) |
| `google-ai-edge/gallery` | [Repo](https://github.com/google-ai-edge/gallery), [LICENSE](https://github.com/google-ai-edge/gallery/blob/main/LICENSE) (**Apache-2.0**) | 2027-01-01 | Kotlin Android app running on-device LiteRT-LM (Android 12+/iOS 17+); relevant only to a future Android feasibility discussion, not MVP core. | High |

### 2.9 Platform integration primary sources

- **[FACT]** [Claude Code hooks reference](https://code.claude.com/docs/en/hooks) and [hooks guide](https://code.claude.com/docs/en/hooks-guide) and [Agent SDK hooks](https://code.claude.com/docs/en/agent-sdk/hooks) (checked 2027-01-01): `PostToolUse` fires after a tool succeeds and can return `hookSpecificOutput.updatedToolOutput` to replace output before the model sees it (built-in and MCP tools); `updatedMCPToolOutput` is the older MCP-only field; lifecycle includes `SessionStart`, `PreToolUse`, `PostToolUse`, `PostToolUseFailure`, `PreCompact`; hooks support matchers, timeouts, exit codes, async/HTTP/prompt/MCP types; on timeout/error the model reads the original output (fail-open behaviour).
- **[FACT]** [Claude Code Code Mode docs](https://code.claude.com/docs/en/code-mode) (checked 2027-01-01): replacement must preserve the built-in tool's output shape — *"If you break this shape, Claude can get the unredacted output"*; telemetry/OTEL tool spans capture original output **before** the hook runs; `uncutOutputNote` (v2.1.331+) can expose a path to uncut text; hook crash/timeout/invalid JSON → original output.
- **[UNVERIFIED]** Secondary release-note sites date `updatedToolOutput` to Claude Code v2.1.121 (2026-04-28); primary docs confirm the field but not the exact version date.
- **Confidence:** **High** for documented hook semantics; **Low** for secondary version dating.

---

## 3. Comparison: capabilities, dependencies, platform, privacy, cost

**[FACT]** cells derive from the sources above; **[INFERENCE]** cells are analytical judgements, not measurements.

| Project | Core capability vs MVP | Dependencies / runtime | Platform & integration | Privacy posture | Likely cost & constraints |
| --- | --- | --- | --- | --- | --- |
| mhsenam TokenSaver | Closest: deterministic local compaction + recoverable original + MCP retrieval by line range | Node ≥22; `@modelcontextprotocol/sdk`, `zod` | Claude Code, Codex, opencode, Qoder, Copilot CLI + universal MCP | Local-only per README; retained 24h default | MIT (notice obligation). Stacking with RTK warned against by vendor. Bytes/4 estimates ≠ billing |
| rtk-ai/rtk | Broad CLI filter coverage + fail-open + bypass + savings tracking | Single Rust binary, Rust 1.91, `unsafe_code=deny` | CLI proxy + agent hook rewriting; optional `rtk-proxy`, pipelines | Local by default; **pipelines may send content to declared models**; optional proxy sees provider API traffic; RTK Pro offers hosted controls | **BUSL-1.1 engine in default binary**; commercial license needed for paid/hosted reuse; RTK Pro paid tiers (free ≤20 people per README); bytes/4 estimates |
| ppgranger token-saver | 36 format-aware processors + Delta + Context Recall + CI quality ratchet | Python ≥3.10, zero runtime deps | Claude Code plugin / PreToolUse wrap + read-only MCP | Local, no network calls in compression path | Apache-2.0 (attribution/NOTICE/patent obligations); ~60 ms vendor-reported overhead; does not intercept `Read`; PreToolUse rewrite risk |
| yildizib plugin | Conservative recoverable truncation, redundant-read guard, audit log, kill switch | Zero deps, Node ≥18 | Claude Code plugin only | Local; full originals written to disk; explicit omission markers | **Archived 2026-12-21** → unsafe as a dependency; highest-value *design reference* |
| faizanOckto skills | Per-turn behavioural discipline, no interception | Skill markdown only | Claude Code skills | No data handling of its own | MIT; guidance quality depends on model compliance; not a capture/storage layer |
| gitstq TokenSaver | Simple line-level CLI compression, 4 strategies | Zero deps, Python ≥3.8 | Shell hook / CLI / pipe | Local-only per README | MIT; single commit → low maintenance confidence; no agent hook/MCP layer |
| HermeticOrmus skills | Environment-variable tuning guidance | CLAUDE.md + plugin manifest | Claude Code | Local config only | MIT; no storage/retrieval capability |
| LiteLLM | Model routing/cost tracking (adjacent, not compaction) | Python package + enterprise directory | Gateway/proxy across 100+ providers | Routes prompts/completions to external providers; enterprise features paid | Split MIT/paid license; **[UNVERIFIED]** reported supply-chain incidents → elevated dependency-risk question |
| Google AI Edge Gallery | On-device inference showcase (out of MVP scope) | Kotlin / LiteRT-LM | Android 12+, iOS 17+ | On-device | Apache-2.0; not relevant to capture/store/retrieve MVP |

### Cross-cutting findings

1. **[FACT]** Every vendor percentage in the compaction projects is **output-byte/token reduction on fixtures** (often bytes/4 estimates), **not** end-to-end task cost, quality, or prompt-cache impact. `ppgranger/token-saver` states this caveat explicitly. This matches `docs/BENCHMARK_PLAN.md`'s requirement to measure cost and quality together.
2. **[FACT]** Claude Code's `PostToolUse` hook can replace output via `updatedToolOutput` only *after* the tool has run and telemetry has seen original output; shape mismatch or hook failure leaks original output. Therefore a hook is **not a privacy boundary**, only a context-window optimization surface (see `docs/SECURITY.md`).
3. **[INFERENCE]** Recovery/reversibility models divide into: (a) save full original to local disk + explicit pointer/marker (`yildizib`, `ppgranger`, `mhsenam`), (b) re-run/bypass the command (`rtk bypass`), (c) no recovery (guidance-only skills). Model (a) best fits the MVP's "full original storage → reversible summary → targeted retrieval" architecture.
4. **[INFERENCE]** No audited candidate implements all four MVP pillars with an Apache-2.0-or-later, privacy-preserving, quality-gated design. The field is strong on *deterministic format-aware compression* and weak on *measured end-to-end cost/quality* and *controlled targeted retrieval of originals*.

---

## 4. What can be learned or adapted conceptually (no code/assets copied)

**[RECOMMENDATION]** Treat the following as *ideas to design independently*, not as code to vendor or port:

1. **Fail-open everywhere** (`rtk`, `yildizib`, Claude Code hooks): any hook/parser error must leave the original output intact and never block the session; mirror `docs/SECURITY.md` defaults.
2. **Explicit recoverability contract** (`mhsenam` `output_slice`, `yildizib` disk-saved full output + marker): every summary should carry a stable reference to the stored original plus an exact range/offset or ID for targeted retrieval; avoid silent loss.
3. **Lossless-first hierarchy** (`yildizib`, `ppgranger`): exact minification/folding/deduplication → structured head/tail + error lines → lossy summary only when necessary, with an explicit marker of what was omitted. Keep dense or error-critical outputs at **0% compression** rather than risk correctness.
4. **Format-aware deterministic processors with a quality ratchet** (`ppgranger` CI baselines): define a small corpus of representative captured outputs, keep CI failing on regression, and prefer deterministic parsers over a second LLM call (no added inference cost/latency/non-determinism).
5. **Auditability and kill switch** (`yildizib` `log.jsonl`, `TOKEN_SAVER_DISABLE=1`; `mhsenam` `stats`; `rtk gain`): log every intervention with enough data to compute *net* savings including read-backs, and provide a single global disable switch.
6. **Reversible boundaries** (`Claude Code hooks` docs): design assuming `PostToolUse` replacement is neither a security boundary nor retroactive; assume shape must match and original output may exist in telemetry.
7. **Explicit stacking policy** (`mhsenam` warning about RTK): the MVP should detect or warn about other output-compressing hooks to avoid double compression and unpredictable quality.
8. **Licensing hygiene** (`rtk` BUSL-1.1 engine, `anthropics/skills` GPL-3.0 third-party notice, `litellm` enterprise carve-out): verify *file-level and transitive* licenses before adoption; do not infer compatibility from a repo's headline license.

### What cannot be reused / adopted as-is, and why

| Candidate | Cannot reuse as-is | Reason **[FACT / INFERENCE]** |
| --- | --- | --- |
| `rtk-ai/rtk` default binary / `rtk-engine` | As a bundled dependency in a possibly paid/hosted product | **[FACT]** `engine/LICENSE` BUSL-1.1 prohibits offering the work or derivative as a paid/hosted product/service; Additional Use Grant is limited to RTK AI Labs' distributed binaries. **[INFERENCE]** Only an Apache-only `--no-default-features`/`rtk-oss` build avoids this, pending owner/legal verification |
| `yildizib/claude-code-token-saver-plugin` | As a dependency | **[FACT]** Archived read-only since 2026-12-21 |
| `ppgranger/token-saver` `wrap.py` PreToolUse rewrite | As an unmodified interception pattern | **[INFERENCE]** Rewrites commands before execution; conflicts with the MVP's reversible/capture-first framing and needs explicit safety review |
| `mhsenam` / `gitstq` / `faizanOckto` / `HermeticOrmus` code or text | Direct copying into product | **[INFERENCE]** Task mandates conceptual learning only, no code/asset copying; also `mhsenam` requires Node ≥22 and adds MCP SDK + zod dependencies that the MVP has not approved |
| `LiteLLM` | As MVP core | **[FACT]** Solves provider routing, not tool-output capture/reversibility; **[UNVERIFIED]** reported supply-chain incidents warrant risk review before any adoption |
| Vendor benchmark numbers | As our targets or claims | **[FACT]** Fixture-level byte reductions with bytes/4 estimates; no independent reproduction in this audit |

---

## 5. Open questions and recommendations requiring owner approval

**Separated from facts above — none of the following has been decided or implemented.**

### Questions for owner
1. **License risk appetite:** Do we permit *any* BUSL-1.1 component (e.g., `rtk-engine`), or restrict dependencies to Apache-2.0/MIT only? Does the future product intend paid/hosted distribution, which would trigger BUSL restrictions?
2. **Target harness priority:** Claude Code first (`PostToolUse` + MCP), or harness-agnostic CLI/MCP proxy first? Hook shape-matching and telemetry leakage affect the security model.
3. **Primary language/runtime:** Rust (single binary, no runtime deps, `unsafe_code=deny`), Python (zero runtime deps, easy processors), or Node/TypeScript (MCP SDK ecosystem, Node ≥22)? Owner must approve before any implementation.
4. **Privacy boundary:** Must original outputs stay strictly on-device with no proxy involvement? Are optional model-assisted summaries and shared/community pipelines explicitly out of scope?
5. **Retention & recovery UX:** What local retention period and maximum disk footprint for stored originals? How should the user inspect/restore a full original (explicit range ID, CLI command, MCP resource)?
6. **Success criteria:** Confirm that end-to-end task cost, quality regression, and prompt-cache impact — not byte-reduction percentage — are the acceptance gates in `docs/BENCHMARK_PLAN.md`.
7. **Instruction conflicts:** Confirm `docs/ARENA_PLAYBOOK.md` → `docs/ARENA_TEAM_PLAYBOOK.md`, and branch naming (`agent/a2/task-002-ecosystem-audit` vs current `arena/de1684f5-openagent-efficiency`).

### Recommendations (subject to approval)
- **R1.** Adopt *concepts* from `yildizib` (fail-open, recoverable markers, audit log, kill switch, lossless-first), `ppgranger` (format-aware deterministic processors + CI quality ratchet + deliberate 0% compression), and `mhsenam` (explicit original-ID/range recovery + MCP retrieval pattern) — designing all code independently.
- **R2.** Exclude `rtk-engine` / default `rtk` binary / `rtk-proxy` / shared pipelines from MVP dependencies unless owner approves BUSL-1.1 terms or an Apache-only build is independently verified.
- **R3.** Treat Claude Code `PostToolUse.updatedToolOutput` as an *integration surface*, not a privacy boundary; document this explicitly in `docs/SECURITY.md` in a later, owner-approved task.
- **R4.** Do not add a provider-routing gateway (LiteLLM or equivalent) in the MVP; it addresses a different layer and adds supply-chain exposure.
- **R5.** Before any implementation, commission a dedicated dependency/license review covering transitive dependencies and third-party notices (as demonstrated by `anthropics/skills` GPL-3.0 notices).

---

## 6. V0 verification and honest status report

| Check | Status | Evidence |
| --- | --- | --- |
| Links usable (primary sources) | **PASS** | All repository/LICENSE/manifest/docs URLs listed in §2 were fetched successfully on 2027-01-01 |
| Dates stated | **PASS** | Date checked stated per source; notable repo activity dates recorded where observed |
| Evidence per major claim | **PASS** | Each candidate has primary URLs, exact license ID/link, evidence summary, and confidence |
| Fact / inference / recommendation separation | **PASS** | Explicit labels throughout; §5 separated from §§1–4 |
| License obligations explained | **PASS** | MIT notice obligation, Apache-2.0 attribution/NOTICE/patent terms, BUSL-1.1 Additional Use Grant & Change Date, MIT/paid split in LiteLLM |
| No product code / other agent files changed | **PASS** | Only `reports/discovery/A2-ecosystem-audit.md` added |
| Benchmarks / runtime tests / builds | **NOT RUN** | Out of scope for V0 and task contract; no claims made |
| Independent license/legal review | **NOT RUN** | Requires owner/legal; license text quoted as fact, compatibility not asserted |
| Code-level audit of candidates | **NOT RUN** | Only READMEs, LICENSE files, and manifests were fetched; no source files cloned or reviewed |
| Secondary claims (LiteLLM incidents, hook version date) | **BLOCKED (low confidence)** | Not confirmed from primary advisories; explicitly marked `[UNVERIFIED]` |
| Implementation / performance claims | **NONE** | Discovery only |

---

## 7. Source index (all checked 2027-01-01)

1. https://github.com/mhsenam/claude-codex-token-saver — https://github.com/mhsenam/claude-codex-token-saver/blob/main/LICENSE — https://raw.githubusercontent.com/mhsenam/claude-codex-token-saver/main/package.json
2. https://github.com/rtk-ai/rtk — https://github.com/rtk-ai/rtk/blob/develop/LICENSE — https://github.com/rtk-ai/rtk/blob/develop/engine/LICENSE — https://github.com/rtk-ai/rtk/blob/develop/Cargo.toml
3. https://github.com/ppgranger/token-saver — https://github.com/ppgranger/token-saver/blob/main/LICENSE — https://github.com/ppgranger/token-saver/blob/main/pyproject.toml
4. https://github.com/yildizib/claude-code-token-saver-plugin — https://github.com/yildizib/claude-code-token-saver-plugin/blob/main/LICENSE
5. https://github.com/faizanOckto/claude-token-skills — https://github.com/faizanOckto/claude-token-skills/blob/main/LICENSE
6. https://github.com/gitstq/TokenSaver — https://github.com/gitstq/TokenSaver/blob/main/LICENSE
7. https://github.com/HermeticOrmus/token-optimization-skills — https://github.com/HermeticOrmus/token-optimization-skills/blob/main/LICENSE
8. https://github.com/anthropics/skills — https://github.com/anthropics/skills/blob/main/LICENSE — https://raw.githubusercontent.com/anthropics/skills/main/THIRD_PARTY_NOTICES.md
9. https://github.com/modelcontextprotocol/modelcontextprotocol — https://github.com/modelcontextprotocol/modelcontextprotocol/blob/main/LICENSE
10. https://github.com/BerriAI/litellm — https://raw.githubusercontent.com/BerriAI/litellm/main/LICENSE
11. https://github.com/google-ai-edge/gallery — https://github.com/google-ai-edge/gallery/blob/main/LICENSE
12. https://code.claude.com/docs/en/hooks — https://code.claude.com/docs/en/hooks-guide — https://code.claude.com/docs/en/agent-sdk/hooks — https://code.claude.com/docs/en/code-mode
