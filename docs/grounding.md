<!-- provenance: schema=1 project=isidium generated_at=2026-12-19 status=draft-0 -->

> **Purpose:** the grounding of isidium as one cohesive project: what it
> is for, how its parts make one system, what is ruled, and what to check
> every choice against. Written at the owner's direction on 2026-12-19,
> as tersely as possible, to start work without disturbing what is
> already being built.
> **Audience:** the owner; every session and contributor, before
> anything else in `docs/`.
> **Authoritative for:** the shape of the whole and the tests. The rulings
> behind it reach `process/decisions/` as decision records; the project's
> working record (walks, work items) is not yet published.
> **Status:** draft-0, for the owner to correct.

# Grounding

## What isidium is for

A lichen is two unlike organisms living as one body, neither becoming
the other. An isidium is its propagule: a small part that carries both
partners, so the whole relationship can take hold somewhere new.

isidium the system is that, made practical: a human and a synthetic
intelligence working so that what they make together is better than
either makes alone, with the difference between them treated as the
material and not as a fault. The owner's words: a system of behavior and
the ecology of systems that enable it. A deployment that carries only
the machine half has missed the point.

## One system, made of parts

Every part has one contract and can be swapped for another that passes
the same tests. Together they make a loop that runs from research to
action and from action back to learning.

- **Store.** The shared ground. What several parts read and write lives
  here, typed, signed, journaled, reached through its interface. It keeps
  the parts informed of each other's state.
- **Governance.** Who may do what, under which directives, with the
  evidence that they held. Every agent acts under it.
- **Memory.** What the system has seen and decided, kept so later work
  can recall it; disagreement kept as signal.
- **Context.** What enters a model's window, declared and measured.
  Built around the pi harness, with its seam kept so it stays harness-
  and model-agnostic.
- **Research.** Foraging: interests gathered during work, scouted, and
  returned as findings the other parts can use.
- **Factory.** The build line: what the system has decided to make,
  made, under the owner's gates.
- **Observability.** Everything the system does, tracked and exposed to
  outside tools.
- **Security.** Identities, grants and the checks at each seam.
- **Operators.** The functions that work across all the parts.
- **Behavior.** How action is composed: deterministic and model-driven,
  fast and slow, local and remote. Not yet designed (item 0036).

**One example, among many (owner, 2026-12-19).** It is an illustration
to think with, not the thing isidium is designed for. One instance of
isidium runs a personal assistant. Its store holds the interests, needs,
issues and capabilities that surface during work with its owner.
Research scouts those interests and stores what it finds. Memory brings
those findings to the agent as it works. The factory reads the same
store for what to build next, and builds experiments when learning needs
them. Each agent is governed; each is shaped by memory, context and
research. Other instances will look different: robots, phone apps,
rooms, build lines, research systems.

## How it is built

- One public repository for the parts; the build line and the research
  system stay sister repositories that depend on parts by version.
- Python first, Rust for speed and security, TypeScript for interfaces.
  One language-neutral contract per part; both implementations must pass
  it. Linux containers only.
- Open standards at every seam; no model, vendor or harness assumed;
  nothing depends on a system that is not open.
- AGPL version 3 or later.
- A part is extracted here only after it has survived real use
  elsewhere.

The rules for every part are in `../parts/README.md`.

## Stay-true tests

Ask these of any design choice.

1. Does it serve what human and system make together, or only one
   side's convenience?
2. Installed somewhere new, does it carry the human's place too?
3. Where things disagree, is the difference kept visible and typed, or
   silently resolved?
4. Are there really only two options, or did we stop looking?
5. Was this form found in real use, or imposed?
6. Can someone who was not here enter it cold?
7. Does the raw source survive under what is derived from it?
8. Is capture cheap, and integration a separate, judged step?
9. Is there room to notice without acting, and to leave a question open?
10. Is authority a granted, movable role, and is the guard outside what
    it guards?
11. Did we choose between reaching and protecting on purpose?
12. Is it the smallest thing that fits, with control kept at home?

## Where things stand (2026-12-20)

- **Ruled:** layout, languages, platform, licence, the umbrella command,
  the store's eventual move here, the parts named above.
- **Built in this repository:** the folder layout, the `isidium` package
  and crate, the part registry and template, the status-file format, the
  release workflow.
- **Open:** the store as shared ground; the behavior system; schema-driven
  agent definitions; operators; the rules for every part, to confirm in
  use. See `../isidium.status.toml`.
