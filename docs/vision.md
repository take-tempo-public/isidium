<!-- provenance: schema=1 project=isidium generated_at=2026-08-11 status=draft-0 -->

> **Purpose:** the founding statement of what isidium is, why it exists, and what it refuses to be.
> **Audience:** the owner, collaborating agents, and future contributors.
> **Authoritative for:** project identity and scope. **Defers to:** `docs/principles.md` on conduct, `docs/architecture/overview.md` on structure.
> **Status:** draft-0 — written during the architecture-research phase; every claim here is open to revision until the first design ceremony closes.

# Vision

## The name

An *isidium* is a lichen's vegetative propagule: a small outgrowth that breaks
off carrying **both** partners of the symbiosis — fungus and alga together — so
the whole living relationship can travel and re-establish elsewhere. That is
this project in one word. The sibling projects in this ecosystem carry the same
family of names — the tailor, the reused stones, the symbiosis — and isidium
completes the set: **the detachable,
self-sufficient part that carries the whole relationship inside it.**

## What isidium is

Isidium is a **library of interoperable parts with module-swappable seams**,
harvested from working projects once they survive real use. It is the
extraction target of an ecosystem in which working systems (sartor, spolia, and
successors) establish practice, elevate recurring friction into enforcement,
tune that enforcement against reality, and only then extract the result here as
a versioned, composable, vendorable part. Nothing is built reusable-first.

It is a harvest, not a greenfield. The source projects already contain the
blueprint under other names: a system model with a one-way dependency law, an
extraction-readiness gate, a memory substrate with a documented extraction
contract, a governance charter with a portable constitutional core, and a
proven provenance/handoff-integrity kit that has already survived one real
cross-project extraction. Isidium's work is to give these one grammar, one
face, and one home.

Three commitments shape everything:

1. **One face for every part.** Every part — deterministic or probabilistic —
   presents the same manifest and answers the same question ("does this
   composition hold?") through one contract signature. The composer never
   branches on what kind of part it is holding. This *seam grammar* is the
   library's first deliverable, because modularity without interoperability is
   just tidy isolation.

2. **The probabilistic port is the differentiator.** Classical
   ports-and-adapters and every contract-testing tool assume deterministic
   adapters. The source projects built — without naming it — a working contract
   for a nondeterministic component: a schema envelope enforced synchronously, a
   self-repairing retry, a statistical acceptance gate, and cost and version as
   first-class contract terms. Naming and shipping that pattern is the ground no
   existing tool occupies.

3. **The system uses itself.** Isidium's own documentation, discoverability,
   governance, and memory are built from isidium parts as they mature. Its
   design process — this document included — is recorded with the same
   provenance discipline it ships, and becomes part of its own corpus.

## The pillars

Beyond the part library itself, isidium hosts **behavior corpuses** — typed,
importable, provenance-carrying bodies of capability:

- **Operators** — behaviors and capacities an embodiment can draw on: typed
  edit-operator vocabularies, refusing gates, curation grammars, scaffolds,
  review ensembles. Importable capacities, not an architecture.
- **Memory** — the substrate contract (sources, units, scopes, assembly),
  admission gates (salience, grounding, terms), compaction and decay, designed
  forgetting, and the transition mechanisms between heterogeneous models of
  memory.
- **Governance** — the portable constitutional core, enforcement as mechanism
  (guards returning verdicts, adapters owning host semantics), provenance and
  attribution, and the amendment ceremony that lets a constitution change
  without losing its history.

Provenance is not a fourth pillar; it is the plane all three stand on. Every
record carries who (accountable human), what instrument (vendor-qualified
agent), when, and from what it descends.

## What isidium refuses to be

- **Not a zoo.** The corpus grows only from behaviors that surfaced in real
  work and survived use. Volume is a risk, not a goal: a library of many small
  parts degrades its own selection unless curation and routing are first-class.
  Mostly empty by design, at first, is correct.
- **Not a live dependency.** Downstream projects take pinned, vendored copies
  with recorded lineage. Independence today; canonical by convention, not by
  coupling.
- **Not a framework.** Consumers adopt parts piecewise through a composable
  API. Any part is usable alone; no part requires the rest.
- **Not finished.** Isidium holds its structures as provisional, built to be
  tested: falsifiable claims
  over absolute ones, futures left unenumerated, decisions that may be held
  open on purpose.

## Who it serves

The immediate consumers are the ecosystem's own systems: the sister
applications that seeded it (which become its first and second consumers — the
gate every part must pass), a self-hosted deployment, and a multi-agent workstation. Beyond them, it
is conceived as the core for a broad range of work whose future uses are
deliberately not all known. The API is designed for consumers we have not met.

## The wager

Decomposing a working stack into parts dissolves the moat the union provided.
Isidium's answer is that **the seam grammar itself is the defensible claim**:
the thing that lets deterministic and probabilistic parts, across three
languages and many projects, compose under one contract discipline — with the
probabilistic port as the entry no one else has named. If that holds, the
library is more than the sum of its harvested parts. That is the bet this
project exists to test.
