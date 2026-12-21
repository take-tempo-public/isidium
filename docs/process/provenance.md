<!-- provenance: schema=1 project=isidium generated_at=2026-08-11 status=draft-0 -->

> **Purpose:** isidium's provenance and attribution conventions — what every durable artifact carries and why.
> **Audience:** the owner, collaborating agents, contributors.
> **Authoritative for:** provenance stamping and record attribution in this repo. **Defers to:** `docs/process/privacy.md` on what may not appear at all.
> **Status:** draft-0 — adopts the ecosystem's proven schema 1; open refinements listed at the end.

# Provenance

This design process is part of isidium's own provenance. Every durable
document records where it came from, from its first commit — the process is
being documented as it happens, and that record ships with the project.

## The stamp

Every durable doc opens with one HTML comment before the title:

```
<!-- provenance: schema=1 [session=<uuid>] [branch=<name>] [commit=<short-sha>] [actor=<git-identity>] [agent=<vendor/model|human>] generated_at=<YYYY-MM-DD> status=<draft-0|...> -->
```

Adopted from the ecosystem's schema 1, which has two consumers and real data
behind it. Field notes:

- **`actor` vs `agent` are separate on purpose.** `actor` is the accountable
  human (matches git identity); `agent` is the executing instrument,
  vendor-qualified, never inferred. Accountability stays with a person;
  reliability becomes measurable per instrument; the pair is team-composition
  provenance.
- **No fingerprint in the stamp.** A self-reported fingerprint is circular
  (it would change every time the doc changes). Fingerprints belong in an
  external ledger, recorded at generation and re-checked at consumption; the
  comparison — not a field — is what catches corruption.
- **Fingerprint comparisons run over decoded, newline-normalized text**, never
  raw bytes (a CRLF checkout must not read as corruption).

## Privacy tiers (what a stamp may disclose)

- **Tier 0 — shared:** branch, commit, actor (public git identity),
  generated_at, fingerprint. Nothing git does not already disclose.
- **Tier 1 — opaque join key:** session identifiers. Resolvable only by the
  transcript's owner; meaningless to anyone else. Safe to publish *as opaque
  keys*; never publish anything that would let them dereference.
- **Tier 2 — never shared:** transcript content, raw captures, private
  evidence. Crosses a trust boundary only via a curated document.

## Context headers

Durable artifacts additionally open with a short context header so they are
enterable by someone who was not there (a practice observed live across the
methodology corpus):

- **Purpose** — what this doc is for.
- **Audience** — who reads it.
- **Authoritative for / defers to** — one home per fact; on conflict, the
  named authority wins and the disagreement is a bug to reconcile, not a
  choice to make silently.
- **Status** — draft/decided/superseded, with reconciliation notes appended
  rather than edited in.

A relation vocabulary richer than "descends from" is available when lineage
matters: *descends-from* (an ancestor) vs *moves-in-relation-to* (a source the
work has never left).

## Citation of source projects

Source-project material is cited by reference as `project:relative/path` —
never copied wholesale (copying is an extraction event with its own ceremony).
Citations are point-in-time claims: the sources drift, and this harvest found
their self-descriptions stale in load-bearing places. A cited claim that
matters gets re-verified against the source's HEAD before anything builds on
it.

## Commits

Commits by an agent carry a `Co-Authored-By` trailer naming the instrument.
Session join keys in commit trailers are Tier 1: permitted, opaque. (Whether
`actor` should be a role rather than a personal name in the public repo is
open — `docs/questions/open-questions.md` Q-P3 — as is the committer-email
choice.)

## Open refinements

- A ledger (per-session JSONL shards, events generated/consumed/failed/
  blocked, joined on read, never aggregated) is part of the kit isidium will
  vendor; it is not yet wired into this repo. Until then, stamps without
  ledger events are the honest state and say so here.
- Record-level provenance for corpus facts — (valid-time, recorded-at,
  recorded-by, supersedes) on the fact itself, plus admission justification for
  anything an automated writer admits — is the designed target for the corpus
  parts, not yet instantiated here.
