<!-- provenance: schema=1 project=isidium generated_at=2026-08-11 status=decided -->

# 0001 — `[decided]` Inception: name, repo, and privacy posture

> **Assumes:** the reader knows isidium's ecosystem role (`docs/vision.md`).
> **Descends from:** the 2026-08-01 design pass upstream; the project-scaffold kit's Phase-0 gates; the 2026-08-11 architecture-research session.
> **Expected reader:** the owner; future contributors wondering why the repo started the way it did.
> **Does not cover:** the open-development decision (Q-P2), licensing (Q-P1), or the public org push — all still open.
> **Status:** decided 2026-08-11.

## The pressure

The ecosystem's scaffold rules make three decisions irreversible and therefore
first: the permanent name, the privacy posture, and the repo's location. All
three had to close before any content landed, because history is append-only
and a name or a leak committed once is committed forever.

## Decided

1. **Name: `isidium`** — chosen before `git init`, per the one-project-one-
   identity principle. Directory = repo = future package identity. The
   biological reading (the lichen's propagule — the detachable part that
   carries the whole symbiosis) is recorded in `docs/vision.md`; whether it is
   the *official* origin story is Q-N3.
2. **Location: a flat sibling in the dev root** — never nested under another
   project, so tooling identity (session slugs, memory, caches) survives.
3. **Privacy posture: private-then-harvest, publishable-by-construction.**
   The repo is private today; every *tracked* byte is written to be
   publishable from the moment it is written (tracked = public). `private/`
   (git-ignored) is the only local home for sensitive material. This satisfies the standing rule that a public
   version is never a flipped private repo: if the history stays clean by
   construction, this repo *can* move to the public org intact; if anything
   sensitive ever lands in history, the public version becomes a fresh sibling
   receiving curated content — the rule already anticipates that fallback.
4. **`.gitignore` written before `git init`**; secrets patterns blocked as a
   backstop, not a permission.
5. **Provenance from the first commit**: stamps on durable docs, agent
   co-authorship trailers on commits, this decision record.

## Deliberately not decided here

The public push itself (Q-P2), the license (Q-P1), the committer-identity
question for the public org (Q-P3), and the brand relationship (Q-B1). Each
gets its own record when it closes.

## The firebreak

If tracked history is ever found to contain material that violates
`docs/process/privacy.md`, the posture reverts from "publishable intact" to
"curated fresh sibling" — and that reversal is recorded here as a dated
addendum, not an edit.
