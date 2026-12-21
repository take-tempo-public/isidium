<!-- provenance: schema=1 project=isidium generated_at=2026-08-11 status=decided -->

# 0003 — `[decided]` Practices ratification: TDD robustness, the scenario kit, API-first

> **Assumes:** the reader knows the seam grammar (`../../architecture/overview.md`) and has the evidence pair open (`../../harvest/canary-testing-api-practice.md`, `../../harvest/tdd-bdd-api-research.md`).
> **Descends from:** the three owner directions (item 0017); the two evidence docs; the closing owner discussion of 2026-08-11, whose refinements are recorded in `../../work/handoffs/2026-08-11-architecture-session.md`; principle I-31.
> **Expected reader:** the owner; contributors building the testing/gate and composer workstreams.
> **Does not cover:** manifest field-level encodings (item 0014 carries the queue), extraction sequencing (D-5), or spolia-side implementation (proposals travel via the handover flow — no writes into sister repos from here).
> **Status:** decided 2026-08-11 — owner ratification by delegation.

## The pressure

Three owner directions — harden TDD, add domain-fitted BDD, API-first with
our own apps as first consumers — had to move from direction to ratified
practice before the composer schema work (item 0014) bakes semantics into
the manifest. The evidence pair converged from opposite ends on the same
artifact: sartor's `expected.json` fixtures already fuse deterministic
assertions and statistical gates in one file; spolia already authors markdown
scenarios without enforcement; and no external tool compiles one
scenario into both backends. The ground is unoccupied, and the canaries
have already paid for the lessons the practices encode.

## Decided

### 1. The scenario kit is a standalone isidium part

Markdown dialect spec + parser + spec↔test linkage gate + two-backend
compiler + emitters. **Establish in spolia** (the scenarios exist; the
linkage gate is small, against a convention that already holds), **prove, tune, then extract** — the Establish→Enforce→Tune→
Extract flow applied to the practice itself. Sartor becomes the second
consumer by wrapping its eval fixtures in the narrative form. Projections —
doc sections, and optionally a generated `.feature` — are emitters of the
same compiler; the `.feature` projection serves only Gherkin's *ecosystem*
functions (standard reporting formats, contributor legibility): **one-way,
generated, never authored**. The redundancy critique from the external
survey is answered structurally: the two backends check different *kinds*
of contract — structural/schema (deterministic envelope) vs quality
(statistical gate) — which is exactly how the seam grammar already splits
envelope and gate. Ratified with it, the cost pattern: deterministic
backend on every PR; full judge sweep nightly.

(Recorded conflict: the external-practice doc recommended authoring Gherkin
and parsing the `.feature` files ourselves. The canaries went the other
way — spolia rejected Gherkin deliberately at three levels; sartor simply
never adopted BDD (the earlier phrasing "both canaries rejected it"
overstated; correction also noted in item 0017). Practice supersedes: the
house markdown dialect is the authored source; Gherkin is an emitter
target only.)

### 2. Batch is the judge's reference execution mode

The nightly statistical sweep compiles the scenario corpus into one
spolia-style Batch API submission: scenario id as `custom_id`; idempotent
fold; candidate runs stamped by content-hash `prompt_version` so baselines
cannot be polluted. Synchronous judging exists only for local iteration.

### 3. Performance-first binding criteria

Performance is the reason for Rust (owner), joined by security and web-UI
flexibility: **lean PyO3 + napi-rs over UniFFI/WASM**; API surfaces
designed for the crossing (chunky-over-chatty, zero-copy buffers, GIL
release, batch-shaped entry points); **latency joins cost as a first-class
Then-clause**, benchmarked per binding in the conformance runs.

### 4. Wrappers are part of the part; the corpus is the conformance mechanism

Per-language thin idiomatic wrappers ship with the part, each with its own
checked-in API report. The contract lives in the language-neutral layer
(schemas, manifest, scenario corpus), and **the scenario corpus is the
cross-language conformance mechanism**: the same scenarios run through
every binding; divergence is a failing scenario.

### 5. The ten ranked adoptions

All ten from the external-practice doc's ranked list (§4 there, with
landings — isidium at inception / canaries now — as stated per entry):

1. **Diff-scoped mutation gating**; advisory nightly whole-tree; break
   thresholds set explicitly, never defaulted.
2. **Verified fakes mandatory** — a fake without a shared real-vs-fake
   contract suite fails the gate (closes a known class of fake/real divergence).
3. **Retry-as-detector**: green-after-retry fails the gate; flake budget
   with named owners and deadlines.
4. **Diff coverage gated** (`diff-cover --fail-under`) + branch coverage as
   baseline metric; whole-tree % published, never gated.
5. **`pass^k`/`pass@k` + capability-vs-regression split** into manifest and
   Verdict semantics, before the harness port.
6. **Committed per-language API reports**, diff-gated, with
   change-requires-approval branch policy.
7. **The step vocabulary is a published, versioned, owned API surface** —
   adoption 6's tooling applied to it; declarative-scenarios review rule.
8. **Example Mapping** as the scenario-authoring ritual; the red
   unanswered-question cards feed the open-questions register.
9. **Bi-directional contract model for the composer**: manifest = provider
   contract, plan = consumer contract, compatibility proven by static
   comparison; the Verdict's statistical obligation is the extension past
   Pact's deterministic boundary.
10. **Written breaking-change policy** (RFC 1105 taxonomy, extended with
    manifest-capability-removal and probabilistic-behavior-change; PEP 387
    soft deprecation and minimum periods in `maturity`; GODEBUG-style named
    toggles for probabilistic behavior changes) + **the no-back-door
    boundary lint** on canary→isidium imports.

Tool names in the evidence doc are evidence-backed defaults, not pins;
[?]-marked licenses are confirmed via item 0004 before adoption.

### 6. I-31 threaded through the Verdict

The Verdict emits the measure; the cut is contextual. `score` — and every
continuous measure behind the practices above (maturity, flake rates,
mutation scores, latency) — is always emitted by the producer; `ok` is a
projection whose threshold belongs to the consumer: declared in the
manifest/gate context, configurable, recorded, never baked into the
producer. `pass^k`'s k is context-chosen. This lands concretely in item
0014 as threshold-in-context for all scored manifest fields.

### 7. The rejected list

- **No Gherkin import** as an authored format (the generated projection of
  §1 stands).
- **No Pact import** — the bi-directional *model* is adopted; the tool and
  its provider-replay burden are not.
- **No commit-order test-first enforcement** — gameable, hostile to
  single-diff agent work; sartor's evidence-gate entry point (tests stay
  writable; the escape hatch is writing the test) is the mechanism that
  works.
- **No whole-tree mutation gates**, and no gating of whole-tree coverage
  percentages — both ratchet into test-padding, the documented agent
  failure mode. (TCR likewise noted as a datapoint about gate cheapness,
  not a practice.)

## Propagation

Isidium-at-inception adoptions land through item 0014 (manifest and Verdict
semantics) and the gate design. Canary-side adoptions travel as proposals
drafted here and applied owner-side, per the no-writes-into-sister-repos
rule: the spec↔test linkage gate, the CLI `--json` envelope rollout, and
fake↔real conformance are already queued for spolia;
the mutation / diff-coverage / retry-detector set for both canaries follows
the same flow. Item 0017 closes with this record.

## Deliberately not decided here

Manifest field-level encodings (item 0014). Extraction sequencing (D-5) —
the scenario kit proves itself in spolia and does not jump the queue. Where
semver guarantees begin relative to maturity dispositions (D-9). Specific
tool pinning and the [?] license confirmations (item 0004 / D-2). The
held-open unification of the ecosystem's guard-result type with the Verdict
(`overview.md`) stays held open.

## The firebreak

If the linkage gate cannot hold the ~1:1 spec↔test convention in spolia
without constant exception traffic, or the two-backend compiler forces
scenarios into imperative drift (the documented BDD killer), the specific
commitment is amended by a dated entry here — and the fallback is
*labelled* unenforced discipline per the canaries' own meta-rules, never
silent divergence.
