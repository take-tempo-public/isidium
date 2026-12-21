<!-- provenance: schema=1 project=isidium generated_at=2026-08-11 status=draft-0 -->

> **Purpose:** the architecture concept — the seam grammar, the part anatomy, the corpus layers, the composable API, and the language strategy — with diagrams.
> **Audience:** the owner, collaborating agents, future contributors.
> **Authoritative for:** isidium's structural concepts at the vision level. **Defers to:** `docs/vision.md` on identity, `docs/principles.md` on discipline. Detailed per-part specs will supersede sections here as they are written.
> **Status:** draft-0 — a design concept, not an implemented system. Open forks are tagged `[held open]` and mirrored in `docs/questions/open-questions.md`.

# Architecture overview

## 1. The ecosystem cycle

Isidium sits inside a flow, not at the top of a hierarchy. Working projects
establish and prove practice; isidium extracts, names, and versions it; the
projects then consume it back as pinned, vendored copies — never as live
dependencies.

```mermaid
flowchart LR
    subgraph working["Working projects (testbeds & consumers)"]
        SA[sartor]
        SP[spolia]
        FUT[future projects]
    end
    subgraph isidium["isidium"]
        EX[extract & name<br/>readiness gate:<br/>boundary-clean ∧ contract-frozen ∧ second-consumer]
        LIB[part library<br/>+ behavior corpuses]
    end
    subgraph consumers["Early consumers"]
        HL[a self-hosted deployment]
        AS[a multi-agent workstation]
    end
    SA -- "survived practice" --> EX
    SP -- "survived practice" --> EX
    FUT -- "survived practice" --> EX
    EX --> LIB
    LIB -- "pinned vendored copies<br/>(provenance headers, diff-proved)" --> SA
    LIB -- vendored --> SP
    LIB -- vendored --> HL
    LIB -- vendored --> AS
```

Two flows matter and they are different:
- **Upstream (harvest):** a part enters isidium only through the readiness
  gate, carrying the source revision it forked from.
- **Downstream (vendor):** consumers copy pinned versions with per-file
  provenance headers; equivalence is proved by mechanical diff. A consumer that
  must *re-implement* a contract (rather than reuse the implementation) is the
  strongest evidence the contract is real — arguably stronger than a second
  reuse. `[held open]` whether the gate should require one re-implementation.

## 2. The part: one anatomy, one face

Every part is described by a manifest and exposes one contract signature. The
composer touches exactly two things: `contract.holds()` and `double`.

```mermaid
classDiagram
    class Part {
        surface: entrypoints + types
        deps: allow/forbid, enforced_by lint
        contract: holds(input) -> Verdict
        maturity: gate status (computed, not felt)
        version: semver | behavior-artifact version
        cost: per-invocation (money, latency, tokens)
        double: stand-in(s) for composition testing
    }
    class Verdict {
        ok: bool
        reason: string
        score?: float
    }
    class AssertionBackend {
        deterministic parts
        ok = invariant holds
    }
    class StatisticalBackend {
        probabilistic parts
        envelope: schema+invariants, always-on, synchronous
        gate: score >= threshold AND regression <= epsilon
    }
    Part --> Verdict : contract.holds()
    Verdict <-- AssertionBackend
    Verdict <-- StatisticalBackend
```

Key properties, each inherited from proven practice:

- **The composer never branches on part kind.** Assertion and statistical
  backends sit behind one signature. (The ecosystem already runs a working
  ancestor of `Verdict`: a frozen guard-result type — blocked flag plus ordered
  messages — whose docstring states the property precisely: a guard *returns*
  its verdict instead of printing and exiting, so behavior can be asserted on
  directly. Unifying that type with `Verdict` makes every existing guard an
  isidium contract for free. `[held open]` — the unification.)
- **Adapters own host semantics.** Exit codes, hook protocols, and CI wiring
  differ per host and that difference is load-bearing (one host blocks on exit
  2, another on any nonzero). The contract carries meaning; adapters carry
  process semantics. A part's manifest declares its **reach** — which hosts its
  enforcement actually binds — kept honest by a test, because a rule enforced
  only in one tool does not travel.
- **A probabilistic part ships two doubles and runs in two lanes:** a
  deterministic stub (fast, free, reproducible CI) and a statistical gate
  (slow, paid, label-gated). Its green is inductive evidence, never proof, and
  is labeled as such.
- **Boundaries are enforced by construction, per language.** The manifest's
  `deps` field is declarative; each language supplies a backend (Python: AST
  import-root walk that catches lazy/TYPE_CHECKING imports plus a
  string-literal agnosticism lint; TypeScript and Rust: equivalents to be
  selected). `[held open]` — the TS/Rust backend choices.

## 3. The corpus layers

Behavior corpuses (operators, memory, governance) share one compiled-from-
records architecture, proven across two research corpora:

```mermaid
flowchart TB
    R["records — append-only source of truth<br/>(adversarially verified, schema-versioned, provenance-stamped)"]
    P["projections — compiled digests<br/>(disposable, regenerated diff-driven, never hand-edited)"]
    REG["registers — tensions & opportunities<br/>(disagreements held open as first-class signal)"]
    M["map — the self-query entry point"]
    V["vocabulary — controlled tags<br/>(new terms proposed with a distinct-from statement, never sprinkled)"]
    R --> P
    R --> REG
    P --> M
    REG --> M
    V -.governs.-> R
    V -.governs.-> P
```

Invariants: every compiled claim traces to a record; every record traces to a
source; disagreements are preserved, never resolved away by the compiler;
author ≠ auditor; bounded cost per run. The raw layer is the *negative*; the
projections are *prints* — rewrite freely in a layer backed by an immutable
layer underneath (rewrite-at-read, not rewrite-at-ingest).

## 4. The composable API

Consumers adopt parts piecewise. The API surface is the seam grammar itself:

- **Discovery:** a machine front door (`llms.txt`-style) plus a compiled,
  citable knowledge layer; each part's manifest is machine-readable, so "what
  parts exist, at what maturity, at what cost" is a query, not a document hunt.
- **Composition:** parts wire through their surfaces; the composer verifies a
  composition by calling `holds()` across the assembly and reading verdicts.
  Context assembly is treated as **compilation, not retrieval** `[held open]`:
  declared, individually addressable blocks under explicit position/priority/
  eviction policy — which yields capability scoping by *exclusion* (a block
  removed before the first token cannot be overridden back in).
- **Adaptive consumption:** an application implementing only some pillars
  consumes only those seams; the API degrades gracefully to whatever subset is
  present. No part requires the rest.
- **Selection is a first-class risk.** Research evidence: growing a capability
  library imposes a selection tax (shadowing between similar entries) that
  per-entry quality gating does not prevent. The registry therefore budgets the
  candidate set per task, detects interface collisions at write time, and
  ships maintenance operators (merge/prune/rerank) from the start.

## 5. Language strategy: prototype → freeze → core

```mermaid
flowchart LR
    subgraph proto["Prototype (Python + TypeScript)"]
        PY["Python parts<br/>strict mypy, src-layout,<br/>zero runtime deps default"]
        TS["TypeScript parts<br/>strict tsc, NodeNext,<br/>declaration + dist/ emit"]
    end
    subgraph freeze["Contract freeze"]
        CF["surface unchanged N cycles<br/>+ conformance fixtures extracted<br/>from prototype behavior"]
    end
    subgraph core["Core (Rust)"]
        RS["Rust implementation<br/>passes the same fixtures<br/>bindings back to Py/TS"]
    end
    PY --> CF
    TS --> CF
    CF --> RS
    RS -- "bindings" --> PY
    RS -- "bindings" --> TS
```

> **Ruled 2026-12-18.** Rust arrives piece by piece, called from Python, with the Python implementation as the
> oracle its replacement is tested against. Python comes first; Rust is for speed and security; TypeScript is for
> interfaces. See `../../parts/README.md`.

Rules of the road:

- **The prototype's behavior corpus becomes the core's test fixture.** A part
  moves to Rust only after its contract freezes, and the Rust implementation
  must pass the fixtures the prototype generated. The migration is *derived*
  from the manifest (which already declares what is deterministic), not
  guessed.
- **Do not harden a v0.1 understanding.** The ecosystem's own tooling roadmap
  warns that premature implementation locks in early understanding; the same
  caution governs Rust timing. The operator algebra in particular has named
  open problems; it stays in prototype until they close.
- **Dependency-light survives the port.** The rejection of a heavyweight
  compaction engine in the research pass was a rejection of a heavy dependency,
  not of Rust — the embeddable, auditable, few-dependencies value must be
  consciously preserved in the core.
- Baselines: Python — strict mypy, ruff (incl. security lints), src-layout,
  `py.typed`, one gate script as the single definition of green, uv, boundary
  tests as data. TypeScript — `strict` plus `noUncheckedIndexedAccess`,
  `exactOptionalPropertyTypes`, `isolatedModules`, `verbatimModuleSyntax`,
  declarations emitted to `dist/`.

## 6. The operator stack (the triad)

The governance extraction names the runtime shape isidium serves: **memory
supplies context, governance directs posture, and the operator (the model)
occupies the space between them.** The operator algebra sketched in the
ecosystem's cognition research — verbs as weighted functional vectors
(resolve, witness, problematize, contextualize; consolidate, fade, ripen…),
with *posture* as a setting of the whole field — is the candidate formalism for
that middle layer.
`[held open]` — the algebra's basis is admittedly non-orthogonal; it stays a
research object until the geometry is mapped.

## 7. What early consumers exercise first

- **A multi-agent workstation and a self-hosted deployment:** multi-agent identity and attribution (per-agent
  signing keys; observability as a day-one contract), typed task contracts on
  handoffs, wake semantics, kill switches at multiple granularities, and an
  outbound guard that runs *outside* the agent so the agent cannot bypass it.
  These are the first consumers that are multi-principal from day one — which
  stresses the disclosure plane the single-tenant sources never ran.
- **The research pipeline:** the curation grammar (typed flag verbs, exactly-
  once routing, implicit weak-no), two-phase watermarks, staged sha-gated
  writes, deterministic rendering with integrity panels, tiered-model
  orchestration justified by artifact durability.
- **Publication:** the docs site consumes the memory substrate to make isidium
  self-describing — dogfooding that doubles as the substrate's second-consumer
  test.
