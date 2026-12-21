<!-- provenance: schema=1 project=isidium generated_at=2026-08-11 status=draft-0 -->

# Privacy boundary

Isidium is developed in the open (destination: `take-tempo-public/isidium`).
Every tracked byte must therefore be publishable from the moment it is written —
there is no "clean it up before we publish" phase. This document is the rule
set; it is enforced socially now and mechanically as soon as the governance
enforcement part exists (see the open-questions register).

## Rules

1. **Tracked = public.** Anything `git add`-ed is treated as already published.
   PII, personal documents, raw captures from sister projects, credentials,
   internal URLs/hostnames, and anything about third-party organizations never
   land in tracked files.
2. **`private/` is the only local home for sensitive material.** It is
   git-ignored at the repo root. Working notes that need sensitive context live
   there and are referenced from tracked docs by pointer, never by content.
3. **Cite by reference, never by wholesale copy.** Source-project material is
   cited as `project:relative/path` (e.g. `sartor:docs/system-model.md`). Copying
   a sister project's file into isidium is an *extraction event* that follows the
   readiness gate and gets a provenance stamp — not an ad-hoc paste.
4. **Public claims, private evidence, joinable keys** (ecosystem principle P9).
   Tracked documents may carry opaque keys — session ids, commit shas, project
   names — that only the evidence owner can dereference. They must not carry the
   raw evidence itself when that evidence is private.
5. **Names and identity.** The accountable human's public git identity is the
   only personal identifier that appears in tracked content. Third parties
   never appear by name.
6. **Secrets have no sanctioned form in-tree**, including in `private/` where
   avoidable. `.gitignore` blocks the common shapes (`.env`, keys, credentials)
   as a backstop, not as permission.

## Incident response

A leak that reaches a commit is not fixed by a follow-up commit: history is
public. Response is (a) rewrite history before any push, or (b) if already
pushed, rotate the secret / treat the data as disclosed, then scrub. Record the
incident in the decision log — append-only history (P14) applies to our
mistakes too.
