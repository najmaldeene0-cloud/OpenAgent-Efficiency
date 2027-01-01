# A2 — Dependency, Licensing and Technical Research: Stage 1 Rust Dependency Review

- **Agent:** A2 — Dependency, Licensing and Technical Research Engineer
- **Date of inspection:** **2027-01-01** (UTC). Every URL and query below was executed on this date.
- **Permission:** Research and documentation only. **No `Cargo.toml` or `Cargo.lock` exists or was created, no dependency was added, no code was written, no owner decision was altered.**
- **Allowed write path:** `reports/foundation/A2-dependency-review.md` only.
- **Evidence labels:** **[FACT]** observed directly from the repository or a primary source on 2027-01-01 · **[INFERENCE]** reasoned conclusion, not measured · **[RECOMMENDATION]** proposal requiring owner approval · **[NOT RUN]** not executed.
- **Verification level:** **V0 (documentation)** only. **No build, compile, test, `cargo audit`, `cargo tree`, `cargo deny`, or benchmark was run** — see §1.3 for why.

---

## 1. Preconditions checked before starting

### 1.1 Repository and baseline state

| Check | Result |
|---|---|
| Current branch | `arena/de1684f5-openagent-efficiency` (session branch, status `pr_open` for PR #3) |
| Task text says "create an independent branch and open a PR to main" | **Conflict with `AGENTS.md` / session constraint:** the session is bound to one branch. Per session rules, work continues on the current branch and is pushed only to it; §7 records this for the owner. |
| `docs/OWNER-DECISIONS.md` on this branch | **Absent.** It exists only on `origin/main` (`f5b9709`, PR #7 merged 2027-01-01 19:21 UTC). |
| Local `main` | `f5b9709` (`docs: merge approved owner decision baseline`); `715eec9` is its parent. |
| Working tree before this task | Clean except untracked `reports/discovery/A2-ecosystem-audit.md` (the committed deliverable of PR #3; content identical to `origin/arena/…` at `bdce1ce`). |
| `Cargo.toml` / `Cargo.lock` / `src/` / `tests/` | **Do not exist.** Repository is documentation-only (verified by `find`). |
| `reports/foundation/` | Did not exist; created for this task's single allowed file. |

### 1.2 What the approved owner decisions require (source: `origin/main:docs/OWNER-DECISIONS.md`, read via `git show`)

**[FACT]** Extracts that constrain this review:

- **OD-01 (A)** — MVP is **Stage 1 only**: local capture, privacy-safe persistence, deterministic processing, traceable summary, bounded retrieval.
- **OD-03** — **Rust**, local-first **standalone CLI**; "Pin the Rust toolchain and dependencies; use reproducible builds where practical"; **Linux first**; no Windows/macOS support claim until built and tested; keep core independent from CLI argument parsing; **no daemon/cloud/MCP in Stage 1**.
- **OD-02 (C)** — **Dual mode**: default path must not persist unredacted originals; exact byte recovery only by explicit user opt-in in a **local encrypted vault**, secure key handling, retention/deletion controls; secret detection is imperfect and must never be presented as a guarantee.
- **OD-04 (A)** — **SQLite for metadata/indexes + separate payload files**; opaque random record IDs; **SHA-256** over the bytes actually persisted (redacted payload by default, ciphertext for opted-in raw); "Do not store a plain SHA-256 digest of unredacted plaintext"; atomic write-and-rename; path/symlink containment; WAL/journals/logs must not contain plaintext raw payloads or keys; explicit retention; local backups; bounded retrieval.
- **OD-05 (A)** — **No command execution** in Stage 1 (no shell/process/network/external tool execution).
- **OD-06 (A)** — **Offline/local-only by default**: no Stage 1 outbound traffic, telemetry, provider integration, or remote sync.
- **OD-07 (A+C)** — Prefer exact components under **MIT or Apache-2.0** after checking **version, transitive tree, notices, distribution model**; **no copyleft or source-available** (incl. RTK engine) without separate approval; "A repository-level license label alone is insufficient"; no third-party implementation is adopted by the decision; **each dependency needs provenance, license evidence, security rationale, maintenance assessment**.
- **OD-08** — V0–V4 gates; no efficiency claim before V4.
- **OD-09** — Untrusted tool output; least privilege; secret-free logs; path/symlink containment; **fail closed** on policy/integrity/key errors.
- **OD-10** — One task = one branch = one PR; record the **actual** branch name when the environment overrides the prescribed pattern.

**[FACT] Consequence:** OD-04 and OD-02 make a **SQLite engine** and **cryptographic primitives** (hash, CSPRNG, AEAD, password KDF) the only technically unavoidable non-std facilities. Everything else is optional.

### 1.3 Environment of inspection (limits what could be verified)

| Tool | Present | Version / note |
|---|---|---|
| `git` | yes | 2.39.5 |
| `python3` | yes | 3.11.2 (used for the index analysis in §3) |
| `gh` | yes | authenticated as `najmaldeene0-cloud` |
| `gcc`, `make` | yes | gcc 12.2.0, GNU Make 4.3 |
| **`cargo` / `rustc` / `rustup`** | **NO** | `command not found` → **no compilation, no `cargo tree`, no `cargo audit` possible** |
| `sqlite3`, `pkg-config` | **NO** | `command not found` |
| OS | Debian 12 (bookworm), Linux 6.1.158+ x86_64 | — |
| Outbound HTTP | `api.github.com`, `crates.io` API, `github.com` reachable; `index.crates.io` and `raw.githubusercontent.com` were **not** reachable from the shell | All registry data was therefore read through the GitHub-hosted sparse index mirror (`rust-lang/crates.io-index`) and the crates.io JSON API. |

**[FACT] Therefore, explicitly NOT RUN:** compilation, `cargo tree`, `cargo audit`/`cargo deny`, tests, benchmarks, binary-size measurements, timing measurements. See §6.

---

## 2. Method and its honest limitations

**[FACT] What was actually done**

1. Fetched per-crate metadata (version, `license` string, `rust_version`/MSRV, publish date, declared dependencies with `req`/`optional`/`kind`/`target`/`default_features`, feature tables) from the crates.io **sparse index** hosted at `https://github.com/rust-lang/crates.io-index` via the GitHub contents API, for every crate named in this report and for every transitive crate discovered.
2. Fetched the crates.io JSON API for direct candidates and for packages whose repository could not be located (`zmij`, `lexopt`, `find-msvc-tools`, `anstyle`, `cap-std`, `rustix`, `smallvec`, `memchr`, `unicode-ident`, `hybrid-array`, `universal-hash`, `fallible-streaming-iterator`, …).
3. Fetched upstream `Cargo.toml` / `LICENSE*` files from the source repositories via the GitHub contents API to confirm license text and file names.
4. Computed an **approximate Linux (`x86_64-unknown-linux-gnu`) dependency closure** with a purpose-written Python resolver (semver range matching, default-feature handling, optional-dependency activation through feature tables, build dependencies included, `dev` dependencies excluded, non-Linux `target` expressions excluded — including `cfg(any())` which is never true). Results in §3.3.
5. Cross-checked every crate in those closures against **RustSec advisory-db** entries (`crates/<name>/*.md`) and against the GitHub Advisory Database (`/advisories?ecosystem=rust&affects=<crate>`), and compared advisory `patched`/`unaffected` bounds with the resolved versions. Result in §4.

**[FACT] Limitations that must not be glossed over**

- The closure is **computed, not resolved by Cargo**. It assumes one version per crate, does not model duplicate major versions, `[patch]`, `resolver = "2"` unification edge cases, or per-target feature unification. Treat counts as ±1–2 and **verify with `cargo tree` on the Linux target before adopting anything**.
- Because `cargo audit` could not run, §4 is a **manual comparison of published advisory metadata**, not a completed audit. Absence of a finding here is not evidence of absence of a vulnerability.
- MSRV numbers are the crates' declared `rust-version`, not a tested build.
- No source code of any crate was reviewed line by line. Maintenance judgement uses stars, open-issue counts, last-push dates and publish cadence only.

---

## 3. The minimum candidate set for Stage 1

### 3.1 Requirements derived from the approved decisions

| Stage 1 need | Source | Can `std` alone do it? |
|---|---|---|
| Transactional metadata store + indexes | OD-04 (SQLite mandated) | **No.** `std` has no database engine. |
| Separate payload files, atomic rename, `fsync`, permissions | OD-04 | **Mostly yes** (`std::fs::File::sync_all`, `std::fs::rename`, `std::os::unix::fs::PermissionsExt`). |
| SHA-256 of persisted bytes | OD-04 | **No.** `std` has no cryptographic hash. Implementations must not be hand-written. |
| Opaque random record IDs / nonces | OD-04, OD-02 | **No.** `std` has no OS CSPRNG. |
| AEAD encryption for the opt-in vault | OD-02 | **No.** Hand-rolled crypto is unacceptable. |
| Password-based key derivation for the vault | OD-02 | **No.** |
| Best-effort zeroing of key material in memory | OD-02/OD-09 | **Partially** (`write_volatile` + `compiler_fence`; not guaranteed against copies/swap). |
| JSON metadata/summary encoding | Architecture §4 "structured summary", OD-04 metadata | **Partially**; `std` has no JSON serializer. Hand-rolling JSON is feasible but is exactly where escaping bugs live for untrusted tool output (OD-09). |
| CLI argument parsing | OD-03 standalone CLI | **Yes** — `std::env::args` is sufficient for a small command set. |
| Path containment / symlink checks | OD-04/OD-09 | **Yes, carefully** — `std::fs::symlink_metadata`, `std::fs::canonicalize`, `O_NOFOLLOW` via `std::os::unix::fs::OpenOptionsExt` (`custom_flags`). Needs dedicated tests. |
| Structured error types | general | **Yes** — manual `Display`/`Error` impls are routine. |
| Regular expressions | deterministic parsers | **No**, but **not required**: deterministic line/format scanners (`lines()`, `starts_with`, `split_once`) cover Stage 1 parsers without a regex engine. |

### 3.2 Direct candidates, assessed one by one

All versions below are the latest non-yanked release on 2027-01-01. **License strings are quoted exactly as published** by the crates.io API (`license` field), which is the value Cargo records from the crate's manifest.

#### D-01 · `rusqlite` 0.44.0 (+ `libsqlite3-sys` 0.41.0) — **ACCEPT FOR REVIEW**

| Field | Evidence **[FACT]** |
|---|---|
| Purpose | Safe Rust wrapper over SQLite. Sole implementation path for the OD-04 "SQLite metadata + separate payload files" requirement. |
| License | `rusqlite` **MIT**; `libsqlite3-sys` **MIT** (crates.io API; upstream `rusqlite/rusqlite:Cargo.toml` declares `license = "MIT"`, `LICENSE` file confirmed MIT text). Bundled SQLite is **SQLite public domain** per sqlite.org — *not re-verified from sqlite.org in this session*; flagged for the owner's license file. |
| Transitive (Linux, `bundled`, default features) | 12 crates: `bitflags`, `fallible-iterator`, `fallible-streaming-iterator`, `hashbrown`, `hashlink`, `libsqlite3-sys`, `pkg-config`, `rusqlite`, `smallvec`, `vcpkg`, plus `cc`, `find-msvc-tools`, `shlex` via `bundled`. Without `default-features` the `hashbrown`/`hashlink` pair drops out (10 crates). |
| Maintenance | `rusqlite/rusqlite` pushed **2027-01-01** — same day; latest release `v0.44.0` (2026-12-10); 4 643 stars, 182 open issues, not archived. |
| Vulnerability indicators | 16 advisories in the GitHub Advisory Database, **all historical** (latest 2022-06-17) and **none affecting 0.44.0**: e.g. GHSA-q89g-4vhh-mvvm (`>=0.25.0,<0.25.4` / `>=0.26.0,<0.26.2`), UAF CVEs 2021-45713…45719 — all `<0.26.2` or `<0.23.0`. `libsqlite3-sys`: RUSTSEC-2026-0459 (CVE-2026-119375, local memory exposure from a crafted `-wal` file) **patched `>=0.39.0`**; resolved 0.41.0 is **not affected**. |
| Complexity / risk | **Highest of the set.** Pulls a C compiler toolchain into the build (`cc`), **185 325 lines of C SQLite source** bundled inside `libsqlite3-sys` 0.41.0, `build.rs` scripts, and (if enabled) `pkg-config`/`vcpkg` build-script probing of the host. `bundled` avoids a system-library version dependency (good for reproducible builds) but makes the C surface part of our supply chain; prebuilt-binary reproducibility depends on the toolchain pinning OD-03 already requires. Advisories for SQLite itself appear regularly (CVE-2026-119375 is from 2026-10), so **an update process with a re-check cadence is a precondition, not an optional nicety**. |
| Can `std` replace it? | **No.** OD-04 names SQLite. The alternative to `rusqlite` is hand-writing persistence (out of scope, and worse). |
| Defer? | **No.** It is the storage layer; Stage 1 cannot start before it. **But** the `bundled` vs system-SQLite choice, the per-version update owner, and the SQLite public-domain notice belong in the implementation contract. |
| Recommendation | **ACCEPT FOR REVIEW** — propose `rusqlite = { version = "0.44", default-features = false, features = ["bundled"] }`; pin exact version in `Cargo.lock`; record the bundled SQLite version in `NOTICE`. |

#### D-02 · `sha2` 0.11.3 — **ACCEPT FOR REVIEW**

| Field | Evidence **[FACT]** |
|---|---|
| Purpose | SHA-256 integrity verification required by OD-04 (hash of the bytes actually persisted). |
| License | `MIT OR Apache-2.0` (crates.io API and upstream `RustCrypto/hashes:sha2/Cargo.toml`). |
| Transitive (Linux) | 7 more: `cfg-if`, `cpufeatures`, `crypto-common`, `digest`, `hybrid-array`, `libc`, `typenum`. All `MIT OR Apache-2.0`; `libc` is `MIT OR Apache-2.0`. |
| Maintenance | `RustCrypto/hashes` pushed 2026-12-29; `sha2` 0.11.3 published **2026-11-30**; 2 401 stars; not archived. RustCrypto publishes through GitHub OIDC trusted publishing (`trustpub_data` present) — a positive supply-chain signal. |
| Vulnerability indicators | 2 advisories, both for `0.9.7` only (GHSA-xpww-g9jx-hp8r, GHSA-fc7x-2cmc-8j2g; patched 0.9.8), plus RUSTSEC-2021-0100 (`<0.9.8`). **Resolved 0.11.3 is not affected.** |
| Complexity / risk | Small, pure Rust, no build script, no C. MSRV **1.88** (`edition = "2024"`). One transitive surprise to note: `digest 0.11` renamed its dependency `common` → package `crypto-common`; do not confuse it with the unrelated 2019 crate literally named `common`. |
| Can `std` replace it? | **No.** |
| Defer? | **No** — OD-04 requires hashing at write and read time. |
| Recommendation | **ACCEPT FOR REVIEW**; one of two crates with the best provenance in the set. |

#### D-03 · `getrandom` 0.4.4 — **ACCEPT FOR REVIEW**

| Field | Evidence **[FACT]** |
|---|---|
| Purpose | OS CSPRNG for opaque record IDs (OD-04) and AEAD nonces/salts (OD-02). |
| License | `MIT OR Apache-2.0`. |
| Transitive (Linux) | `cfg-if`, `libc` (3 crates total including itself). `r-efi`, `wasm-bindgen`, `js-sys` are target-gated and excluded for Linux (verified: `r-efi` is `cfg(all(target_os = "uefi", …))`). |
| Maintenance | `rust-random/getrandom` pushed 2026-12-30; 0.4.4 published 2026-12-07; OIDC trusted publishing present; not archived. |
| Vulnerability indicators | **0** entries in the GitHub Advisory Database; **no** RustSec entry under `crates/getrandom` (directory absent) at check time. |
| Complexity / risk | Very small, pure Rust + `libc`, no build script. Available since 0.3; API changed across 0.3→0.4, so the version must be pinned. |
| Can `std` replace it? | **No.** Reading `/dev/urandom` by hand is possible but is exactly the kind of subtle, security-relevant code that must not be reimplemented. |
| Defer? | **No.** Required for IDs and any vault crypto. |
| Recommendation | **ACCEPT FOR REVIEW.** |

#### D-04 · `serde_json` 1.0.158 — **ACCEPT FOR REVIEW (with an explicit size/need decision)**

| Field | Evidence **[FACT]** |
|---|---|
| Purpose | Serializing/deserializing the structured summary and metadata records (Architecture §4). Untrusted tool output flows through it, so a battle-tested parser matters (OD-09). |
| License | `MIT OR Apache-2.0`. |
| Transitive (Linux, default features, **no** `derive`) | 4 more: `itoa` (`MIT OR Apache-2.0`), `memchr` (**`Unlicense OR MIT`** — dual license, so MIT can be elected), `serde_core` (`MIT OR Apache-2.0`), `zmij` (**`MIT`**, dtolnay's float formatter, published via crates.io by `dtolnay`). |
| Notes that matter | `serde` and `serde_derive` appear in `serde_json`'s manifest but **`serde` is gated `target = "cfg(any())"` (never active on Linux)** and `serde_derive` is a dev-dependency — so **neither is in the runtime closure unless we add `serde/derive` ourselves**. Verified directly against the index entry for 1.0.158. Conversely, `serde_core` also declares `serde_derive` with `target = "cfg(any())"`; attempting to build that combination is intentional dead-code-protection, not a dependency. |
| Maintenance | `serde-rs/json` pushed 2026-12-30; 1.0.158 published **2026-12-30**; 5 775 stars; not archived. |
| Vulnerability indicators | Three advisories dated **2026-12-06**, all patched at `>= 1.0.156`/`1.0.157`: RUSTSEC-2026-0649 (RawValue validation bypass from a `Map`), RUSTSEC-2026-0650 (stack overflow parsing `Value` with `$serde_json::private::RawValue`), RUSTSEC-2026-0659 (non-UTF-8 error text for `bool` map keys). **Resolved 1.0.158 ≥ all patched bounds → not affected.** This is the closest-to-the-wire data point in the whole review: three advisories landed four weeks before this inspection. |
| Complexity / risk | Moderate surface (13 465 code lines), no build-dependent C, `build.rs` present (probe script). Historically one of the most-depended-upon crates on crates.io, which concentrates both trust and attacker interest. |
| Can `std` replace it? | **Partially.** A minimal writer is trivial; a *correct* untrusted-input parser with string escaping, number handling and depth limits is exactly where bugs bite. |
| Defer? | **No** for writing summaries; **arguable** if the summary schema ships as plain text/TSV. If the owner prefers fewer dependencies, deferring is defensible — record the decision either way. |
| Recommendation | **ACCEPT FOR REVIEW**, **without** `serde/derive` in Stage 1 (saves 6 crates: `serde`, `serde_derive`, `proc-macro2`, `quote`, `syn`, `unicode-ident`). |

#### D-05 · `thiserror` 2.0.31 — **ACCEPT FOR REVIEW (low risk; optional)**

| Field | Evidence **[FACT]** |
|---|---|
| Purpose | Ergonomic error types for library + CLI. Pure developer convenience; **no functional requirement in any OD**. |
| License | `MIT OR Apache-2.0`. |
| Transitive (Linux) | 5 more, all proc-macro machinery: `proc-macro2`, `quote`, `syn`, `unicode-ident` (plus `thiserror-impl`). `unicode-ident` is **`(MIT OR Apache-2.0) AND Unicode-3.0`** — the only non-MIT/Apache conjunct in the recommended set and requires carrying the Unicode-3.0 notice. |
| Maintenance | `dtolnay/thiserror` pushed 2027-01-01; 2.0.31 published **2027-01-01** (same day); 5 710 stars; not archived. |
| Vulnerability indicators | **0** advisories in either database at check time. |
| Complexity / risk | Build-time only macro crate; no runtime code. Cost is closure size (6 crates, ~⅕ of the recommended set) for a convenience that ~30 lines of `impl Display for Error` replace. |
| Can `std` replace it? | **Yes, trivially.** |
| Defer? | **Plausible.** |
| Recommendation | **ACCEPT FOR REVIEW** but flag it as the first candidate to cut if the owner wants the smallest possible surface. It adds no capability that `std` lacks. |

#### D-06 · `zeroize` 1.9.2 — **ACCEPT FOR REVIEW (security-positive, optional)**

| Field | Evidence **[FACT]** |
|---|---|
| Purpose | Best-effort clearing of key material and plaintext buffers (OD-02/OD-09 "keep secrets out of … ordinary artifacts"). |
| License | `Apache-2.0 OR MIT`. |
| Transitive (Linux) | **1 crate total** (itself). `zeroize_derive` is behind an off-by-default feature. |
| Maintenance | `RustCrypto/utils` pushed 2026-12-20; 1.9.2 published 2026-11-17; OIDC trusted publishing present; not archived. |
| Vulnerability indicators | **0** in the GitHub Advisory Database; **no** RustSec entry. |
| Complexity / risk | Minimal, no build script, no C. **Honesty note:** zeroization cannot be guaranteed against copies, swap, core dumps or allocator reuse; OD-02 already forbids representing security as guaranteed. |
| Can `std` replace it? | **Partially** (`write_volatile` + `compiler_fence`). The crate is the standard idiom and is cheaper to review than a bespoke equivalent. |
| Defer? | **No reason to.** Costs one crate. |
| Recommendation | **ACCEPT FOR REVIEW.** |

#### D-07 · `chacha20poly1305` 0.11.0 — **ACCEPT FOR REVIEW (only if the opt-in vault is in the first slice)**

| Field | Evidence **[FACT]** |
|---|---|
| Purpose | AEAD encryption for the OD-02 "explicitly opted-in exact-recovery vault". |
| License | `Apache-2.0 OR MIT`. |
| Transitive (Linux) | **18 crates** in total with this crate: adds `aead`, `block-buffer`, `chacha20`, `cipher`, `cmov`, `ctutils`, `inout`, `poly1305`, `rand_core`, `universal-hash`, plus items already present (`cpufeatures`, `crypto-common`, `getrandom`, `hybrid-array`, `libc`, `typenum`, `cfg-if`). All `MIT OR Apache-2.0` or `Apache-2.0 OR MIT`. |
| Maintenance | `RustCrypto/AEADs` pushed 2026-12-25; 0.11.0 published 2026-06-28; not archived. |
| Vulnerability indicators | `chacha20poly1305`: **0** advisories. Two related crates carry advisories that are **already patched at the resolved versions**: `cmov` RUSTSEC-2026-0003 (patched `>=0.4.4`; resolved 0.5.4 — non-constant-time codegen on ARM32) and GHSA-3rjw-m598-pq24 (CVE-2026-50185, aarch64 high-bits, patched `>=0.5.4`); `ctutils` RUSTSEC-2026-0385 (patched `>=0.4.4`; resolved 0.4.9 — non-constant-time masks). `chacha20` RUSTSEC-2019-0029 is `<0.2.3`; resolved 0.10.2. |
| Complexity / risk | This is the point where the dependency tree stops being small: +14 crates of cryptography, every one of which must be tracked. **Note on `aes-gcm`**: it had CVE-2023-42811 (plaintext exposed on tag failure in `decrypt_in_place_detached`, patched 0.10.3) — not chosen here, and a reminder that AEAD crates are not interchangeable. **The actual hard problems are key management, nonce discipline, AAD/binding, and file format versioning — none of which the crate solves.** |
| Can `std` replace it? | **No.** |
| Defer? | **Possible.** OD-02 Option C requires the vault only for the *opt-in* path. If the first slice ships the default redaction path only and shows the opt-in vault as "not yet available", `chacha20poly1305` and `argon2` can wait. That is a scope decision for the owner, not an engineering preference. |
| Recommendation | **ACCEPT FOR REVIEW**, conditional on the vault being in the first slice; otherwise **DEFER**. |

#### D-08 · `argon2` 0.6.0 — **ACCEPT FOR REVIEW (same condition as D-07)**

| Field | Evidence **[FACT]** |
|---|---|
| Purpose | Turn a user passphrase into vault key material. |
| License | `MIT OR Apache-2.0`. |
| Transitive (Linux) | 9 crates: `base64ct` (`Apache-2.0 OR MIT`), `blake2`, `cpufeatures`, `crypto-common`, `digest`, `hybrid-array`, `libc`, `typenum` + itself. |
| Maintenance | `RustCrypto/password-hashes` pushed 2026-11-29; 0.6.0 published 2026-08-27; OIDC publishing present; not archived. |
| Vulnerability indicators | `argon2`: **0** advisories. Related `blake2` RUSTSEC-2019-0019 (`<0.8.1`), resolved 0.11.0 → not affected. |
| Complexity / risk | Default features pull `password-hash` and `getrandom`; `kdf`, `parallel`/`rayon` and `zeroize` are opt-in and should stay off unless needed. **Parameter choice (memory/time/parallelism), salt length, and the "is the passphrase the only secret?" question are ours, and a wrong choice is not caught by any advisory.** |
| Can `std` replace it? | **No.** |
| Defer? | **Same condition as D-07.** |
| Recommendation | **ACCEPT FOR REVIEW**, conditional; otherwise **DEFER**. |

#### D-09 · `clap` 4.6.10 (with `clap_builder`, `clap_lex`, `anstyle`) — **DEFER**

| Field | Evidence **[FACT]** |
|---|---|
| Purpose | CLI argument parsing. **OD-03 explicitly says to keep the core independent of CLI argument parsing** — so this can never be a core dependency, only a thin `main.rs` dependency. |
| License | `MIT OR Apache-2.0` (root `Cargo.toml`, crates.io API). `anstyle` `MIT OR Apache-2.0`. |
| Transitive (Linux, **no `derive`**) | 4 crates total: `clap`, `clap_builder`, `clap_lex`, `anstyle`. With `derive`: +`clap_derive 4.6.9`, which drags in `proc-macro2`, `quote`, `syn`, `unicode-ident` (≈9 crates). `default` enables `std, color, help, usage, error-context, suggestions`; `std+help+usage+error-context` produced the identical 4-crate closure in the computed runs. |
| Maintenance | `clap-rs/clap` pushed 2027-01-01; 4.6.10 published 2026-11-24; 17 085 stars, 481 open issues; not archived. |
| Vulnerability indicators | **0** advisories in either database at check time. |
| Complexity / risk | Mature but large (`clap_builder` is the bulk). Stage 1's CLI has a handful of read-only subcommands. |
| Can `std` replace it? | **Yes.** `std::env::args_os()` plus a `match` on the first argument is enough for `capture`, `summarize`, `retrieve`, `list`, `delete`, each with 2–4 flags, and it eliminates the largest non-core dependency in the set. |
| Defer? | **Yes.** |
| Recommendation | **DEFER.** Add `clap` (no `derive`) only when subcommand/flag combinatorics genuinely justify it, and only in the CLI crate, never in the core library. |

#### D-10 · `lexopt` 0.3.2 — **DEFER** (the smaller alternative to `clap`)

| Field | Evidence **[FACT]** |
|---|---|
| Purpose | A minimal argument parser, offered as the middle ground between `std` and `clap`. |
| License | **`MIT`** (crates.io API; `blyxxyz/lexopt:Cargo.toml`). Note: single-license MIT, not dual. |
| Transitive | **Zero dependencies** (index entry has an empty `deps` list). 1 crate total. |
| Maintenance | `blyxxyz/lexopt` pushed 2026-02-28; 0.3.2 published **2026-02-28**; 431 stars; not archived. Eleven months since the last push — acceptable for a stable parser, but thin. |
| Vulnerability indicators | `lexopt`: **0** advisories in either database. |
| Complexity / risk | 1 316 lines in one file. |
| Can `std` replace it? | **Yes.** |
| Defer? | **Yes** — but this is the one dependency in the review worth considering *before* `clap` if argument parsing is to be delegated at all. |
| Recommendation | **DEFER.** |

### 3.3 What each choice costs in closure size — **[FACT] computed, [INFERENCE] count precision**

| Configuration | Crates | Composition |
|---|---:|---|
| `std` only | **0** | — (cannot meet OD-04 hashing/SQLite) |
| `rusqlite` 0.44 `bundled` alone, `default-features = false` | 11 | includes `cc`, `find-msvc-tools`, `shlex`, `pkg-config`, `vcpkg` |
| `rusqlite` 0.44 `bundled` alone, default features (`cache`) | 13 | +2 (`hashlink`, `hashbrown`) |
| `sha2` alone | 8 | RustCrypto stack |
| `serde_json` alone (no derive) | 5 | `itoa`, `memchr`, `serde_core`, `zmij` |
| `zeroize` alone | 1 | — |
| `thiserror` alone | 6 | proc-macro stack |
| **Recommended minimum: `rusqlite`(`default-features=false`,`bundled`) + `sha2` + `getrandom` + `zeroize` + `serde_json` + `thiserror`** | **32** | see list in §3.4 |
| …plus `rusqlite` `default` features (`cache` → `hashlink`,`hashbrown`) | 34 | +2 |
| …plus vault crypto (`chacha20poly1305` + `argon2`) | 46 | +14 |
| …plus `clap` (no `derive`) | 50 | +4 |

**[INFERENCE]** Roughly: every crypto feature roughly doubles the tree, and the tree is otherwise dominated by `rusqlite`'s bundled-SQLite build chain. If the owner wants the smallest defensible surface, the ordering to cut is `clap` → `thiserror` → `serde_json` (→ `argon2`/`chacha20poly1305` if the vault slips).

### 3.4 Recommended minimum closure (32 crates) — **[FACT] computed from the crates.io sparse index, 2027-01-01**

`bitflags@2.13.4` · `cc@1.17.0` · `cfg-if@1.0.5` · `cpufeatures@0.3.2` · `crypto-common@0.2.2` · `digest@0.11.3` · `fallible-iterator@0.3.0` · `fallible-streaming-iterator@0.1.9` · `find-msvc-tools@0.1.19` · `getrandom@0.4.4` · `hybrid-array@0.4.16` · `itoa@1.0.19` · `libc@0.2.192` · `libsqlite3-sys@0.41.0` · `memchr@2.8.4` · `pkg-config@0.3.34` · `proc-macro2@1.0.113` · `quote@1.0.47` · `rusqlite@0.44.0` · `serde_core@1.0.230` · `serde_json@1.0.158` · `sha2@0.11.3` · `shlex@2.0.1` · `smallvec@1.16.8` · `syn@3.0.15` · `thiserror@2.0.31` · `thiserror-impl@2.0.31` · `typenum@1.20.1` · `unicode-ident@1.0.27` · `vcpkg@0.2.15` · `zeroize@1.9.2` · `zmij@1.0.23`

**Licenses in that closure** (from crates.io API `license` field): **30** crates are `MIT OR Apache-2.0` / `Apache-2.0 OR MIT` / `MIT` (three of them — `rusqlite`, `libsqlite3-sys`, `zmij` — being plain `MIT`); `memchr` is `Unlicense OR MIT`; `unicode-ident` is `(MIT OR Apache-2.0) AND Unicode-3.0`. **No copyleft, no source-available license appears anywhere in the recommended closure** — consistent with OD-07 A+C. **[FACT]**

**Notable transitive packages worth naming** (because a reviewer will ask): `zmij` (2 795 downloads/day-scale: 458 M total, MIT, dtolnay, float formatting — replaces `ryu` in serde_json); `vcpkg` (last publish **2021-06-19**, MIT/Apache-2.0, build-time only, only invoked on Windows/`vcpkg` paths — inert on Linux, but it is a 2021-vintage build script in the tree); `pkg-config` 0.3.34 (build-time, only used if system SQLite is selected instead of `bundled`); `fallible-streaming-iterator` 0.1.9 (last publish **2018-05-02**, MIT/Apache-2.0, 712 lines, `edition = null`); `smallvec` 1.16.8 published 2026-12-31; `syn` 3.0.15 published 2026-12-31.

### 3.5 Deliberately excluded candidates

| Candidate | Why excluded | Evidence |
|---|---|---|
| `rtk-engine` / default RTK binary | **Source-available BUSL-1.1**, explicitly named in OD-07 as requiring separate approval. Not a Stage 1 need. | `rtk-ai/rtk:engine/LICENSE` (BUSL-1.1, Change Date 2030-09-09) — recorded in A2's TASK-002 report. |
| `sqlcipher` / `bundled-sqlcipher` (in `libsqlite3-sys`) | Would encrypt the database; not required by OD-04 (payload files carry the encryption boundary), and the advisory itself notes the `bundled-sqlcipher` path was affected by CVE-2026-119375 in the matching releases. | RUSTSEC-2026-0459 text. |
| `time` / `chrono` / `jiff` | Only needed if timestamps are formatted through a crate. **`std::time::SystemTime`** returns Unix epoch seconds/millis, which is what metadata actually needs. Avoids the `time` RUSTSEC-2026-25727 (CVE-2026-25727, stack exhaustion, patched `>=0.3.47`) and the 25-declared-dependency footprint of `time` 0.3.55. | index entries; advisory text. |
| `regex` | Deterministic parsers for a closed allowlist of formats do not need a regex engine; adds 3 crates and a class of adversarial-input concerns (CVE-2022-24713, `<1.5.5`). | advisory text. |
| `tempfile` | OD-04 specifies our own temp-file-in-destination-dir + `fsync` + atomic rename discipline. `tempfile` is convenient but pulls `rustix` + `once_cell` + `fastrand` + `linux-raw-sys` (6 crates) and its `tempdir` policy is not our atomic-write policy. | index entries. |
| `cap-std` | Attractive for path containment, but 13 crates of capability-runtime machinery — and RUSTSEC-2026-0482 patched a **sandbox escape via trailing slash** at `>= 3.4.6,<4.0.0` / `>= 4.0.3` (resolved 4.0.3 is fixed). For our flat "one data root, opaque IDs, bounded ranges" model, `std` + `symlink_metadata` + `O_NOFOLLOW` is simpler to audit. | RUSTSEC-2026-0482 text. |
| `secrecy` | Not needed on its own if `zeroize` is present and secret-holding types are few; also an extra abstraction layer around the vault. | — |
| `serde` with `derive` | Only justified if `#[derive(Serialize)]` is used; `serde_json` 1.0.158 pulls `serde_core` alone for the runtime path, so `derive` is +6 crates for convenience. | index entries. |
| Any `tokio`/async runtime | OD-05/OD-06: no network, no daemon, no concurrency requirement. | OD-05, OD-06. |
| `serde_yaml`, TOML, config crates | Stage 1 configuration can be environment variables + CLI flags; TOML parsing is not a stated requirement. | OD-01, OD-03. |

---

## 4. Security indicators — what was checked and what was not

**[FACT] Method actually executed (2027-01-01):** every crate in the 46- and 50-crate closures of §3.3 was looked up in (a) `rustsec/advisory-db` under `crates/<name>/`, and (b) the GitHub Advisory Database `ecosystem=rust` filter; each advisory's `patched`/`unaffected` ranges were parsed and compared with the resolved version.

**[FACT] Result:** **26 RustSec advisories** exist across the crates in the closures. **All 26 are non-applicable to the resolved versions** — every one is either fixed by the resolved version, or its affected range is historical (`<0.8.1`, `<0.25.1`, `<1.0.1`, `<1.5.5`, `<0.9.8`, …), or the crate is unaffected per the advisory's own `unaffected` list. Nothing was found that affects a resolved version.

**[FACT] The three most recent advisories touching this dependency family** (all patched before the versions a fresh resolve would pick today):

| Advisory | Crate | Published | Patched bound | Resolved version | Status |
|---|---|---|---|---|---|
| RUSTSEC-2026-0459 / CVE-2026-119375 / GHSA-72w2-rjgg-q729 | `libsqlite3-sys` (bundled C SQLite) | 2026-10-30 | `>= 0.39.0` | 0.41.0 | **not affected** |
| RUSTSEC-2026-0482 / GHSA-hp8f-xmx4-4qrg | `cap-primitives` (path/symlink escape via trailing slash) | 2026-08-20 | `>= 3.4.6,<4.0.0` / `>= 4.0.3` | 4.0.3 (only if `cap-std` chosen) | **not affected** |
| RUSTSEC-2026-0649 / -0650 / -0659 | `serde_json` | 2026-12-06 | `>= 1.0.156` / `1.0.157` | 1.0.158 | **not affected** |

**[FACT] Notable negative result:** `rusqlite` carries 16 advisories but the newest is from **2022-06-17**; the pattern (all-rust FFI lifetime/UAF bugs) was fixed long ago and the crate has been quiet since. `getrandom`, `zeroize`, `clap`, `thiserror`, `regex`, `tempfile`, `argon2`, `chacha20poly1305` had **zero** advisories in both databases on the check date.

**[FACT] What was NOT checked:** `cargo audit`/`cargo deny` (no Cargo), RustSec advisory-db `INFO`/unmaintained notices as a policy gate (the database has an `INFO` category that a scan would surface — our lookup read `crates/<name>` entries only and did not enumerate `rustsec/advisory-db` `*.md` metadata files for `unmaintained` status), yanked-version history for the exact resolved versions (all selected as latest non-yanked), typosquatting or registry-owner verification beyond checking that `published_by` matched the expected maintainer for the four crates fetched through the JSON API (`dtolnay` for `serde_json`/`thiserror`/`zmij`/`lexopt`, `epage` for `clap`, `gwenn` for `rusqlite`/`libsqlite3-sys`, `BurntSushi` for `regex`/`memchr`, `Stebalien` for `tempfile`), OpenSSF Scorecard, reproducible-build verification, and any code review of the crates themselves.

**[INFERENCE]** `rusqlite` + bundled SQLite is the single highest-consequence dependency in the set: it is the largest C surface, it is the one whose advisories are about *the embedded engine rather than the Rust wrapper*, and it changes with upstream SQLite releases. Whatever the owner decides, the implementation contract should name **who re-checks it and how often**.

---

## 5. MSRV, toolchain pinning, and platform constraints

**[FACT]** Highest declared MSRV in the recommended 32-crate closure and the wider 50-crate one: **`rusqlite` 0.44.0 declares `rust_version = "1.89.0"`** (`libsqlite3-sys` 0.41.0: 1.88.0; `sha2` 0.11.3: 1.88; `ctutils` 0.4.9: 1.87; `getrandom`/`zeroize`/`clap`/most others: 1.85; `unicode-ident`/`serde_json`/`serde_core`: 1.71). **[FACT]** OD-03 requires pinning the toolchain; **Rust 1.89+** is the floor this set implies. **[FACT]** Several of the crates use `edition = "2024"` (`rusqlite`, `libsqlite3-sys`, `sha2`, `getrandom`, `zeroize`, `clap`, `chacha20poly1305`, `argon2`, `libc` 0.2.192 …), which is a further reason not to pick a toolchain older than the MSRV floor.

**[FACT] Platform-specific behaviour that the Linux-first target hides:**

- `getrandom` 0.4.4 pulls `r-efi` only on `target_os = "uefi"`, `js-sys`/`wasm-bindgen` only on wasm. **Not** in the Linux closure.
- `libsqlite3-sys` 0.41.0 lists `cc`, `pkg-config`, `vcpkg`, `bindgen`, `prettyplease`, `quote`, `syn`, `sqlcipher-src`, `sqlite-wasm-rs` — all **optional** and activated only by features we would not enable. With `bundled`, the build activates `cc` (→ `find-msvc-tools`, `shlex`) and nothing else. `bindgen`/`pkg-config`/`vcpkg` remained in the computed closure because `libsqlite3-sys`'s **default** feature `min_sqlite_version_3_45_3` depends on `pkg-config` and `vcpkg` — **[INFERENCE]** whether `pkg-config`/`vcpkg` binaries are actually executed depends on the `links` resolution, and this should be confirmed by a real `cargo build -v` on Linux under a clean toolchain before adopting.
- `sha2`'s `cpufeatures` is gated to x86/x86_64/aarch64; harmless on Linux x86_64.
- **[FACT]** Windows/macOS are out of scope for Stage 1 per OD-03; nothing here was verified on those targets.

---

## 6. Explicit NOT-RUN and BLOCKED items

| Item | Status | Reason |
|---|---|---|
| `cargo build` / `cargo check` of any candidate | **NOT RUN** | `cargo`/`rustc` absent from the inspection environment; OD-10 also forbids implementation before a complete task contract. |
| `cargo tree` to confirm the computed closures | **NOT RUN** | No Cargo. The counts in §3.3/§3.4 are **computed approximations** and must be re-derived with `cargo tree --target x86_64-unknown-linux-gnu` before adoption. |
| `cargo audit` / `cargo deny check` | **NOT RUN** | No Cargo, no network access to `index.crates.io` from the shell. The §4 result is a manual index/advisory comparison, not a completed audit. |
| Timing, size, memory measurements | **NOT RUN** | Implementation not permitted; OD-08 reserves measurement claims for V4. |
| Review of crate source code | **NOT RUN** | Scope is dependency/license research; only manifests, license files and registry metadata were read. |
| Verification that SQLite is public domain, from sqlite.org | **NOT RUN** | The bundled-SQLite license is asserted from `libsqlite3-sys` packaging knowledge; the primary sqlite.org copyright page was not fetched. **Flagged for the owner's license file.** |
| Repository-level license for crates whose GitHub repo could not be located (`core-foundation`-style gaps) | **NOT RUN** | Five crates could not be traced to a repo via GitHub search in this session; their license strings come from the crates.io API only. |

---

## 7. Recommendation summary (for the owner's decision — nothing is adopted)

### 7.1 Per-dependency verdicts

| ID | Crate | Version checked | License | Status |
|---|---|---|---|---|
| D-01 | `rusqlite` (+ `libsqlite3-sys`) | 0.44.0 / 0.41.0 | MIT | **ACCEPT FOR REVIEW** — storage layer required by OD-04; propose `default-features = false, features = ["bundled"]` |
| D-02 | `sha2` | 0.11.3 | MIT OR Apache-2.0 | **ACCEPT FOR REVIEW** — OD-04 integrity hash |
| D-03 | `getrandom` | 0.4.4 | MIT OR Apache-2.0 | **ACCEPT FOR REVIEW** — IDs and nonces |
| D-04 | `serde_json` (no `derive`) | 1.0.158 | MIT OR Apache-2.0 | **ACCEPT FOR REVIEW** — summary/metadata encoding |
| D-05 | `thiserror` | 2.0.31 | MIT OR Apache-2.0 | **ACCEPT FOR REVIEW** — convenience only, first to cut |
| D-06 | `zeroize` | 1.9.2 | Apache-2.0 OR MIT | **ACCEPT FOR REVIEW** — one crate, security-positive |
| D-07 | `chacha20poly1305` | 0.11.0 | Apache-2.0 OR MIT | **ACCEPT FOR REVIEW** if the opt-in vault is in the first slice, else **DEFER** |
| D-08 | `argon2` | 0.6.0 | MIT OR Apache-2.0 | **ACCEPT FOR REVIEW** if the opt-in vault is in the first slice, else **DEFER** |
| D-09 | `clap` (no `derive`) | 4.6.10 | MIT OR Apache-2.0 | **DEFER** — `std::env::args_os` suffices; never in the core library |
| D-10 | `lexopt` | 0.3.2 | MIT | **DEFER** — zero transitive deps; consider before `clap` |
| — | `rtk-engine`, `sqlcipher`, `time`/`chrono`/`jiff`, `regex`, `tempfile`, `cap-std`, `secrecy`, async runtimes, config crates | — | — | **REJECT for Stage 1** (§3.5) |

### 7.2 Questions the owner must answer before any `Cargo.toml` is written

1. **Scope of the first slice.** Does Stage 1 v0.1 ship the OD-02 **opt-in encrypted vault** at all, or only the default redacted path? This single answer decides whether `chacha20poly1305` + `argon2` (+14 crates) are in scope now or deferred.
2. **SQLite linkage.** `bundled` (reproducible, C compiler in the build, 185 k lines of C vendored) versus system SQLite (depends on host version, keeps C out of our tree, needs `pkg-config`). OD-04 names SQLite but not which linkage. The research opinion is **bundled**, because OD-03 asks for reproducible builds and Linux-first validation — but it is a decision, not a technical default.
3. **Appetite for the convenience tier.** `thiserror` (6 crates), `serde_json` (5 crates), and later `clap` (4 crates) are all replaceable by `std` at some code cost. Does the owner want the absolute minimum tree (**26 crates**) or the ergonomic one (**32 crates**, later **≈36–50** with the vault and a CLI parser)?
4. **License file and notices.** Confirm the Apache-2.0 text is added to the repository before distribution, and confirm the notice obligations to carry: `memchr` (`Unlicense OR MIT`, elect MIT), `unicode-ident` (`(MIT OR Apache-2.0) AND Unicode-3.0` — Unicode-3.0 notice needed if `thiserror`/`syn` are kept), the bundled SQLite public-domain statement, and the RustCrypto/Apache-2.0 `NOTICE` handling. This document is **not** legal advice.
5. **Version-pinning and re-check cadence.** OD-03 requires pinned dependencies; OD-07 requires evidence per addition. Who re-runs the advisory check, and how often? The gap between `serde_json`'s three 2026-12-06 advisories and a fresh resolve to the fixed 1.0.158 is four weeks — that is the realistic turnaround to plan for.
6. **`pkg-config`/`vcpkg` in the default feature path.** Confirm they are not executed in a Linux `bundled` build, via a real `cargo build -v` once implementation starts.
7. **Branch state for this PR (process).** `GitHub compare` on 2027-01-01 reports `ahead_by: 2, behind_by: 1` for `arena/de1684f5-openagent-efficiency` against `main`: PR #3 contains the TASK-002 report (`bdce1ce`) plus this report (`2ade489`), and is one commit behind `main` (`f5b9709`). Two questions follow. (a) Do you want this dependency review reviewed/merged **as part of PR #3** (two documents, one PR), or do you prefer it as a **separate PR** from a fresh branch off `main` — which the session's single-branch rule prevented A2 from creating? (b) Does a review-only branch need to be rebased onto `f5b9709` before merge, or is that a maintainer action at merge time? A2 did not rebase or force-push.

### 7.3 Recommendations (subject to approval)

- **R1.** Approve in one bundle the five crates with no `std` substitute and no design alternative: **`rusqlite` (bundled), `sha2`, `getrandom`, `zeroize`, `serde_json`** — **26 crates of closure** (the 32-crate list minus `thiserror` and its five transitive crates `thiserror-impl`, `proc-macro2`, `quote`, `syn`, `unicode-ident`). Add `thiserror` (+5 transitive) only if the owner prefers it to hand-written `Error` impls.
- **R2.** Hold **`chacha20poly1305` and `argon2`** until the vault's threat model, key lifecycle, nonce discipline and file format are written down (they are the OD-02/OD-04 details §3 of `OWNER-DECISIONS.md` still lists as gates).
- **R3.** Keep **`clap`/`lexopt` out** of the core library per OD-03; if the CLI needs a parser, prefer `std` or `lexopt` (1 crate, zero deps) over `clap`.
- **R4.** Before adoption, re-derive §3.4 with `cargo tree --target x86_64-unknown-linux-gnu` and run `cargo audit` on the locked tree in the implementation environment — this report's numbers are computed, not resolved.
- **R5.** Do **not** add any dependency outside §7.1 without a new evidence-and-license note in the same format; OD-07 forbids adoption on a repository-level license label alone.

---

## 8. Sources (all checked **2027-01-01**)

**Project records**
1. `origin/main:docs/OWNER-DECISIONS.md` at `f5b97091e9315a332b594ce5303e451f5f93236` (PR #7, merged 2027-01-01 19:21 UTC) — OD-01 … OD-10.
2. `AGENTS.md`, `README.md`, `docs/ARCHITECTURE.md`, `docs/MVP_ROADMAP.md`, `docs/LICENSE_REVIEW.md` on this branch (`715eec9`).
3. `TASKS/TASK-002-ecosystem-audit.md`; `reports/discovery/A2-ecosystem-audit.md` (PR #3, this branch, `bdce1ce`).

**Registry and license evidence**
4. `https://api.github.com/repos/rust-lang/crates.io-index/contents/<sparse-path>` — crates.io sparse index (version, license string, `rust_version`, `pubtime`, dependency and feature tables) for every crate named above.
5. `https://crates.io/api/v1/crates/<name>/<version>` — crates.io JSON API: `rusqlite/0.44.0`, `libsqlite3-sys/0.41.0`, `sha2/0.11.3`, `getrandom/0.4.4`, `zeroize/1.9.2`, `serde_json/1.0.158`, `thiserror/2.0.31`, `chacha20poly1305/0.11.0`, `argon2/0.6.0`, `clap/4.6.10`, `regex/1.13.2`, `tempfile/3.27.0`, `lexopt/0.3.2`, `zmij/1.0.23`, `smallvec/1.16.8`, `memchr/2.8.4`, `unicode-ident/1.0.27`, `hybrid-array/0.4.16`, `universal-hash/0.6.1`, `fallible-streaming-iterator/0.1.9`, `cap-std/4.0.3`, `rustix/1.1.7`, `anstyle/1.0.15`, `find-msvc-tools/0.1.19`.
6. Upstream manifests / license files via the GitHub contents API: `rusqlite/rusqlite:Cargo.toml`, `LICENSE`; `clap-rs/clap:Cargo.toml`, `LICENSE-MIT`, `LICENSE-APACHE`; `serde-rs/serde:serde/Cargo.toml`, `serde_core/Cargo.toml`; `serde-rs/json:Cargo.toml`; `RustCrypto/hashes:sha2/Cargo.toml`; `RustCrypto/AEADs:chacha20poly1305/Cargo.toml`; `RustCrypto/password-hashes:argon2/Cargo.toml`; `RustCrypto/utils:zeroize,Cargo.toml`; `RustCrypto/traits:digest,Cargo.toml`, `cipher/Cargo.toml`; `RustCrypto/stream-ciphers:chacha20/Cargo.toml`; `RustCrypto/universal-hashes:poly1305/Cargo.toml`; `RustCrypto/formats:base64ct/Cargo.toml`; `rust-random/getrandom:Cargo.toml`; `rust-lang/regex:Cargo.toml`; `dtolnay/thiserror:Cargo.toml`; `Stebalien/tempfile:Cargo.toml`; `time-rs/time:Cargo.toml`; `chronotope/chrono:Cargo.toml`; `bytecodealliance/cap-std:Cargo.toml`; `blyxxyz/lexopt:Cargo.toml`; `rust-lang/cc-rs:Cargo.toml`; `comex/rust-shlex:Cargo.toml`; `rust-lang/hashbrown:Cargo.toml`; `kyren/hashlink:Cargo.toml`; `rust-lang/pkg-config-rs:Cargo.toml`; `mcgoo/vcpkg-rs:Cargo.toml`; `servo/rust-smallvec:Cargo.toml`; `rust-lang/libc:Cargo.toml`; `rust-lang/cfg-if:Cargo.toml`; `RustCrypto/hybrid-array:Cargo.toml`; `paholg/typenum:Cargo.toml`; `bitflags/bitflags:Cargo.toml`; `sfackler/rust-fallible-iterator:Cargo.toml`; `sfackler/fallible-streaming-iterator:Cargo.toml`; `sunfishcode/linux-raw-sys:Cargo.toml`; `matklad/once_cell:Cargo.toml`; `smol-rs/fastrand:Cargo.toml`; `sunfishcode/fs-set-times,Cargo.toml`; `sunfishcode/io-extras,Cargo.toml`; `sunfishcode/io-lifetimes,Cargo.toml`; `krisprice/ipnet:Cargo.toml`; `rust-random/rand_core:Cargo.toml`; `dtolnay/itoa:Cargo.toml`; `dtolnay/zmij:Cargo.toml`; `BurntSushi/memchr:Cargo.toml`; `dtolnay/proc-macro2:Cargo.toml`; `dtolnay/quote:Cargo.toml`; `dtolnay/syn:Cargo.toml`; `dtolnay/unicode-ident:Cargo.toml`.

**Advisory evidence**
7. `https://api.github.com/repos/rustsec/advisory-db/contents/crates/<name>` for all crates in §3.3's closures — 26 advisories inspected; the files `crates/libsqlite3-sys/RUSTSEC-2026-0459.md`, `crates/serde_json/RUSTSEC-2026-0649.md`, `-0650.md`, `-0659.md`, `crates/cmov/RUSTSEC-2026-0003.md`, `crates/ctutils/RUSTSEC-2026-0385.md`, `crates/cap-primitives/RUSTSEC-2026-0482.md`, `crates/rustix/RUSTSEC-2026-0486.md` were read in full.
8. `https://api.github.com/advisories?ecosystem=rust&affects=<crate>` and `https://api.github.com/advisories/<GHSA-ID>` for the affected crates named in §4.
9. Repository metadata (`pushed_at`, `archived`, `license.spdx_id`, stars, open issues): `rusqlite/rusqlite`, `RustCrypto/hashes`, `rust-random/getrandom`, `clap-rs/clap`, `serde-rs/serde`, `serde-rs/json`, `RustCrypto/utils`, `RustCrypto/AEADs`, `RustCrypto/password-hashes`, `rust-lang/regex`, `dtolnay/thiserror`, `Stebalien/tempfile`, `bytecodealliance/cap-std`, `rustix`, `rustsec/advisory-db`, `blyxxyz/lexopt`.

---

## 9. Completion evidence (per `AGENTS.md`)

- **Branch actually used:** `arena/de1684f5-openagent-efficiency` — the session branch for PR #3. The task text asked for "an independent branch", which conflicts with the session's single-branch constraint and with OD-10's instruction to record the real branch name when the environment overrides the pattern. **The conflict is reported rather than resolved by guessing**; see §7.2 and the PR description.
- **Base:** `715eec9d951e6480cb0d53ce3705d34dca9cf344`; the branch has one prior commit (`bdce1ce`, the TASK-002 report, from the previous A2 session). This task adds `reports/foundation/A2-dependency-review.md` as a second commit, `2ade48924e6dc20afe52418b2871e12c17482505`, resting on `bdce1ce`. It is **not** rebased onto `f5b9709` (`main`), because that would rewrite a pushed shared branch (forbidden by `AGENTS.md`) and would exceed this task's scope. **§7.2 Q-2 below records the consequence as a decision for the owner:** the branch is one commit behind `main` and therefore does not contain `docs/OWNER-DECISIONS.md`, even though this report cites it (read through `git show origin/main:…`, which is legitimate read-only access to the authoritative branch).
- **Files changed by this task:** exactly one — `reports/foundation/A2-dependency-review.md`.
- **Explicitly untouched:** `Cargo.toml`, `Cargo.lock`, any source/test/CI/workflow/settings file, `docs/OWNER-DECISIONS.md`, other agents' reports, `main`.
- **Commands actually executed:** `git status`, `git branch -a -v`, `git fetch`, `git ls-remote`, `git merge-base --is-ancestor`, `git show origin/main:docs/OWNER-DECISIONS.md`, `git log`, `find`, `mkdir -p reports/foundation`, `gh pr list`, `gh api …` queries against `api.github.com`, and Python 3.11 scripts computing the dependency closures and advisory comparisons described in §2. Exit codes were 0 except the intentional `command -v cargo/rustc/sqlite3/pkg-config` probes (127 = not found), which are reported in §1.3 rather than treated as errors.
- **Test results:** none applicable — **no tests exist and none were run** (V0 documentation task). `PASS`/`FAIL`/`BLOCKED`/`NOT RUN` are stated per item in §6.
- **Known limitations:** computed (not Cargo-resolved) closure; no `cargo audit`; no source review; no cross-platform verification; license strings taken from registry metadata with upstream manifests confirming the main candidates.
