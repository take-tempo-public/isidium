<!-- provenance: schema=1 project=isidium generated_at=2026-08-11 status=draft-0 -->

> **Purpose:** the working principles isidium operates under, restated in full with their provenance.
> **Audience:** the owner, collaborating agents, contributors.
> **Authoritative for:** isidium's conduct and design discipline. **Defers to:** nothing yet — a formal charter with an amendment ceremony is a planned successor (see `docs/questions/open-questions.md` Q-G1).
> **Status:** draft-0. Each entry is restated in full (structural cross-references to other projects' numbering are deliberately avoided; empirical provenance is attributed). Adoption is provisional until isidium's own governance ceremony exists.

# Principles

Sources: the ecosystem's upstream principles corpus (P0–P16, distilled 2026-07
from spolia and sartor practice with incident provenance), the portable core of
sartor's governance charter, spolia's charter discipline, and convergent
practices found independently in lichen. One external framework sits upstream
of sartor's practice and therefore of several entries here: Jeremy Forsythe's
**10 Claude Code Principles** (<https://jdforsythe.github.io/10-principles/overview/>),
cited in isidium docs as 10P-n (Forsythe) to avoid colliding with the
ecosystem's P-numbering — descent and convergence mapped in
`harvest/ten-principles-framework.md`. Entries are grouped; each carries its
origin.

## The meta-flow

**I-1. Establish → Enforce → Tune → Extract.** Practice is established
informally in a working project; recurring friction elevates it to explicit
enforcement; enforcement is tuned against real use; only then is it extracted
into isidium as a reusable part. Nothing is built reusable-first. *Origin:
ecosystem practice across sartor and spolia, named 2026-07.*

**I-2. Extraction-readiness is a status gates report, not a judgment call.**
A part is ready when it is boundary-clean (a lint proves it), contract-frozen
(its public surface is unchanged across release cycles, read from history), and
has a second consumer (a real second caller). Extracting earlier is permitted
only as a recorded, deliberate choice that accepts API churn as the price.
*Origin: sartor extraction doctrine; the 2026-08 design pass.*

## Evidence discipline

**I-3. Evidence before mechanism.** A plausible mechanism read from code is a
hypothesis; label it as such. The first commit on a fix branch is the
instrument or the reproduction, never the fix. Green CI is not evidence if a
test needed a retry. Scope the instrument wider than the hypothesis, or it
confirms your theory by hiding its rivals. *Origin: sartor charter; spolia
binding rules; multiple expensive wrong-fix incidents.*

**I-4. Durable before deep.** The context window is not a store. Hard-won
facts go to their durable home in the turn they are learned. Compaction is an
unannounced data-loss event. A model's assessment of its own context is not
evidence. *Origin: sartor charter; spolia binding rules.*

**I-5. Claims discipline.** Categorical wording ("never / only / always")
appears only where a deterministic mechanism enforces the claim by
construction. Anything resting on model behavior is written as
mechanism-and-effort. No marketing register. *Origin: sartor charter keystone
clause.*

**I-6. A checkable claim is checked before it is written, and cites what
checked it.** For equivalence claims specifically: re-reading is not a method;
diff is. *Origin: spolia charter; repeated fidelity-claim incidents in which
mechanical diffs found what re-reading missed.*

**I-7. Declare the gap; never fill it.** Missing or lost information is
surfaced as missing before anything depends on it. "I did not verify this" is a
required output, not an admission of failure. Reconstructing from plausibility
is a violation, not a favor. *Origin: sartor and spolia charters.*

## Gates and enforcement

**I-8. Enforcement before discipline.** A constraint with no mechanism that
fails closed is not a constraint; it is a hope. The first recognized recurrence
of a failure obligates a mechanism, authored then, on that branch. Where no
mechanism is possible, the gap is declared in the same breath. *Origin: spolia
and sartor charters; measured 25–40% compliance for prose guidance vs ~95% for
gates (lichen coding-kit, convergent).*

**I-9. Judgment to the reasoner, the mechanizable subset to the gate.** Not
everything can or should be a gate: a false positive in a blocking gate is
worse than the gap it closes, because it trains people and agents to bypass.
Known-noisy heuristics stay advisory forever; unambiguous checks block from day
one; families in between ratchet warn→block. *Origin: sartor enforcement
taxonomy; lichen tooling roadmap ("warn, don't block") — the two postures
reconciled by partition.*

**I-10. Gates are not obstacles.** Never weaken, skip, or bypass a gate, hook,
or check on your own initiative. A blocked call is a stop condition: surface
the check's name and message, then stop. Escape hatches, where they exist at
all, are named, scoped, and auditable — a hatch use is a recorded event, not a
silent bypass. *Origin: sartor hook discipline; spolia's cost-gate design
(approval must echo the exact printed estimate; a bare flag approves nothing).*

**I-11. Corrupted input is a blocked gate.** Damaged, truncated, or
fingerprint-mismatched input triggers surface-and-stop as the first output —
never silent reconstruction, however easy. Silent repair is how corruption
stayed invisible across four sessions. *Origin: the 2026-07 handoff-corruption
incident.*

## Artifact integrity

**I-12. Transfer by reference, never by value.** Content that must survive
verbatim crosses session and project boundaries as a durable file plus a
pointer (path + branch + fingerprint), never as text through a clipboard or
terminal. Regeneration is not copying: a fix for a corruption channel can open
a new one at the human/model boundary, so byte-preserving dumps are verified by
diff before being trusted. *Origin: the same incident and its two follow-on
sub-incidents.*

**I-13. Validate at the endpoints.** Channels are untrusted. Boundary-crossing
artifacts are validated at generation and at consumption by the same mechanical
check. Fingerprints live in an external ledger, never in the artifact itself
(self-reported fingerprints are circular). Comparisons run over decoded,
newline-normalized text, never raw bytes. *Origin: the governance kit as built
and twice consumed; the CRLF false-block it survived.*

## Records and provenance

**I-14. Schema before tool; version records from day one.** Records outlive
the tools that write them. Every record format gets a one-page spec and a
schema version field before the first tool ships. A future tool needs a parser,
not a scraper. *Origin: upstream corpus operating rules.*

**I-15. Append-only history, curated projections.** Ground truth accretes and
is never rewritten; corrections are later entries, not edits — even when the
corrected entry is embarrassing. Human- and agent-facing views are derived,
regenerable projections. ("Regenerable" is a claim to be tested by
regenerate-and-diff, not asserted.) *Origin: spolia design practice; the
charter amendment log that preserves its own false sentence as part of the
record.*

**I-16. Attribute the instrument, not just the author.** Every recorded event
carries the accountable human and the executing instrument, vendor-qualified.
Accountability stays with a person; reliability becomes measurable per
instrument. The pair is itself a signal. *Origin: upstream principles;
independently convergent in lichen's infrastructure (per-agent signing keys, so
that who acted, and whether they were allowed to, can be answered from the
commit, the container and the logs alone).*

**I-17. Public claims, private evidence, joinable keys.** Shared artifacts
carry claims plus opaque keys; raw evidence stays in its private home;
curation is the only path evidence takes across a trust boundary. Three tiers:
shared metadata; opaque join keys; never-shared content. *Origin: upstream
principles; the provenance kit's privacy tiers.*

**I-18. Graphs stay virtual until a consumer demands otherwise.** Shared join
keys across stores; derive the graph on demand by joining; no graph database,
no daemons, until a real consumer exists. *Origin: upstream principles;
memory-integration design.*

## System shape

**I-19. Vendor, don't share.** Downstream projects take pinned, vendored
copies with per-file provenance headers naming the source revision.
Equivalence is proved by mechanical diff, never by reading. No live
dependencies, submodules, symlinks, or sibling-directory reaches. *Origin:
upstream principles; the one extraction in the ecosystem that has actually
worked twice was vendored, both times.*

**I-20. Substrate below, wiring beside.** Every part splits into a
project-agnostic substrate and project-specific wiring, with the boundary
enforced by a lint, not a convention. The substrate ships; the wiring ships as
a reference implementation. Dependencies that exist for the wiring's
convenience never enter the substrate. *Origin: sartor memory architecture;
independently re-derived in spolia from the consuming side.*

**I-21. Deterministic core, model at the edge, behind a gate.** Deterministic
modules make no model calls; one seam owns them all. Rendering and verification
are deterministic — if rendering needed judgment it could not be trusted on
exactly the runs that matter most. Where a probabilistic component is
essential, it enters through the probabilistic-port contract: envelope, gate,
cost, version, doubles. *Origin: sartor construction boundary — itself
sartor's adoption of 10P-1 Hardening (Forsythe, see
`harvest/ten-principles-framework.md`); spolia renderer doctrine; the port
design pass.*

**I-22. Compose, don't choose.** When two mechanisms genuinely serve different
regimes, the design answer is a declared composition with the routing factor
named — not a winner. "It depends on X" is a valid, valuable resolution when X
is stated. Disagreement between heterogeneous sources is signal to preserve,
not noise to reconcile away. *Origin: the research corpus's recurring
resolution shape; conflict-as-signal doctrine.*

**I-23. Delete problems rather than solve them.** Prefer the design that
removes a failure channel over the design that hardens it. *Origin: upstream
principles (the clipboard problem was deleted, not hardened).*

**I-24. One project, one identity — named before the first commit.**
Directory = repo = package = tooling identity, chosen before `git init`.
Renames orphan session history, memory, and caches; every one performed in
practice has been messy. *Origin: upstream principles; two documented renames.*

**I-25. Never flip a private repo public.** History publishes with it. Public
versions are new sibling repositories receiving harvested, curated content
only. (This repository was created fresh under that rule.) *Origin: the
project-scaffold kit's privacy-posture gate.*

**I-26. Efficiency is a design-time property.** Loop structure, query shape,
round-trips, memory, and cost are weighed when the design is chosen, not after
it is slow in the field. A correctness-and-code-reuse review that never asks
"how many round trips does this make?" produces a design that fails live.
Atomicity without resumability multiplies the cost of every transient failure.
Observability that cannot measure duration is not observability. *Origin: the
publish-transport incident — four failed multi-minute runs, redesigned to one
six-second run; named by the owner as a standing concern, not a one-off.*

## Working culture

**I-27. Artifacts over conversations.** Conversations are scratchpads; files
in the repository are the memory. Durable artifacts open with a context header
(assumes / descends-from / expected reader / does not cover / status) so they
are enterable by someone who was not there. An artifact without its header is
incomplete even if its body is finished. *Origin: lichen field-guide practice,
observed live across its whole corpus.*

**I-28. Capture is cheap; integration is judged.** Fast capture lands in a
non-canonical layer with destination and ripeness tags, and is drained into
canon by a separate deliberate pass. An undrained item is not a failure. This
is how a corpus accretes without every session minting a canonical entry.
*Origin: lichen litter-layer; spolia's two-speed interest tuning, convergent.*

**I-29. Author ≠ auditor.** Generated knowledge is audited by a structurally
separate, read-only checker that verifies claims against their cited sources
and downgrades what does not match. Both verdicts are stored and rendered;
disagreement is visible, not silently trusted. *Origin: the research corpus
(where a cold audit caught drift on half the pages checked); named in the field
survey as the rarest capability among ~40 comparable projects.*

**I-30. Verify done; never declare done.** "Done" is the output of a close-out
checklist actually run. Held-open is a first-class disposition: clarity about
what is closed is not the same as collapsing what is open. *Origin: spolia and
sartor close-out practice; lichen status-tagging.*

**I-31. Emit the measure; threshold in context.** Wherever fuzzy or
continuous data is interpreted as a stepwise or binary value, the producer
emits the continuous measure, and the binary is a contextual projection whose
threshold belongs to the consumer — declared, configurable, and recorded,
never baked into the producer. Both forms are valuable: the cut serves the
decision, the measure serves the tuning; collapsing to either loses the
other. Existing conformers: the statistical backend's score-vs-threshold
split; `pass^k`'s context-chosen k; maturity as a measured ladder cut
differently per consumer; `context-dependent(X)` resolutions. Forward
relevance: sensing/embodied memory, where sensor-derived measures are
thresholded into events per context. *Origin: named 2026-08-11.*

**I-32. Open standards at every seam.** Formats, intermediates, protocols,
and interchange surfaces are based on open standards used by industry and
open-source communities — everywhere. Where a needed standard does not
exist, isidium authors one **as** an open standard — specified, versioned,
publishable from birth — and the authored branch carries a lifecycle
obligation: **eventually donate it to neutral governance and join the
governing board**, holding a seat rather than the pen. The two branches
are exhaustive: adopt, or author-then-donate; a closed or undocumented
format is never an option, and neither is permanent unilateral ownership
of an open one. (The donation timing follows I-1/I-2 maturity — a
standard is donated once proven, not at birth; the commitment is the
trajectory, recorded per standard.) Existing conformers: the
AuthZEN-shaped decision seam over an owned rule schema (G3 ruling); JSON
Schema for manifests/envelopes; the `.feature` and llms.txt projections
serving ecosystems we do not control; sartor's D-5 open-standards default
(JSON Resume intermediate, standard fonts), convergent. *Origin: owner
posture, stated 2026-08-13 during the governance walk (donate-and-join
clarified same day); already implicit in publishable-by-construction and
schema-before-tool (I-14).*

**I-33. The control plane never leaves home.** The deciding layer — what
runs, what composes, when it changes, whether it keeps running — lives
with the consumer, locally, versioned in their own repository. Remote
services attach as commodity capability behind declared seams (egress,
cost, doubles), never as the orchestrator; no isidium-built system phones
home to ask permission to be itself. This inverts the industry's BYOC
compromise, which returns the data plane while keeping the vendor's
control plane: isidium consumers own both planes, and systems built from
isidium parts deploy at the strictest sovereignty tier (air-gap-capable)
by construction. Existing conformers: the composer's local plan/apply;
vendored parts (I-19); allowlisted egress (G-SEC-11); the provider seam
with doubles; conformance verdicts computed locally. *Origin: the
organization's open·local·bespoke motto read against the 2026 BYOC trend
(`harvest/byoc-posture-analysis.md`); owner-directed capture 2026-08-13.*

**I-34. Transitions are first-rate.** Where models or registers meet, the
transition is a first-class component — contracted, tested, optimized for
the seam, never glue. Every seam declares its species, and the species
assigns its verification: **adapter** (within-register conversion;
fidelity is the bar; verified by round-trip diff), **transducer**
(cross-register transformation between different kinds — duration↔space,
narrative↔statistical, episode↔doctrine, quality↔measure; loss and gain
are constitutive; the bar is a declared characteristic — what it
preserves, colors, discards, adds — verified by characterization and
conformance scenarios, never round-trip), or **held** (a deliberately
uncrossed incommensurability whose gap is the signal; a conversion
appearing there is a defect — premature closure). Model plurality is
embraced with routing factors named (I-22); conflict between models at a
seam is a typed difference, not a defect forcing a winner. *Origin: the
owner's model-pluralism exploration (transitions as first-rate model
states, 2026-08-13/14); the lichen edge-topics transducer thread
(durable artifacts as transducers between modes of time), convergent;
external precedent in effective-field-theory matching and boundary-layer
theory; ratified 2026-08-14.*

**I-35. The methodology ladder: deterministic, then scoped agent, then
invoker.** Prefer methods in this order, and descend a rung only when the
rung above cannot do the work. (1) **Deterministic code everywhere
possible** — faster, more reliable, testable. A tool owns read and write
for its own scope and declares who may call each function. A principal's
grant on a store is read **or** write; a dual grant on the same store is a
ceremonied exception authorized by the owner, recorded with its reason, and
audited — never a default, so it cannot become a back door. The rule is on
direct store access, not on what a principal may call: an invoker may call
a reader tool and a writer tool without holding either grant itself.
(2) **Small, purpose-built agents** only where the work is genuinely fuzzy
— each wrapped in a deterministic mini-harness exposing a very small tool
set; species (reader, writer, auditor, judge, witness, …) drawn from a
declared catalog with per-species default grants; scope enforced at the
tool server, never by which tools the agent happens to have attached; the
smallest adequate model class, configurable per function and per provider.
(3) **The invoker**, which calls the others and passes structured, typed
information in and out — **deterministic by default**; a model invokes only
when the plan itself needs judgment. Every function at every rung carries
an authorization point whose enforcement is a configuration switch: off,
the build runs with declared, witnessed, dangerous trust; on, the
authorization system and zero-trust requirements are enforced with no code
change. *Origin: the owner's ruling in the memory-domain walk, generalized
to the whole system (2026-08-20); sartor's author≠auditor subagent and
call_kind model routing, and the-factory's card dispatch, as practiced
fragments; field precedent for the writer/reader split in CQRS,
Clark–Wilson, maker–checker; ratified 2026-08-20.*


**I-36. A part earns its place at its replaceable seams.** A part is built
assuming it will be replaced — including by a part not from isidium — and that
it will run beside parts it does not control, in tenants that may not use the
rest of isidium. So a part inherits no trust from its origin or its membership;
it **earns trust at each seam**, where trust is **granted and received
explicitly**: the part declares what it reaches (default deny — G-SEC-1), the
composer grants against that declaration, and untrusted context cannot grant
capability (G-SEC-7). The seam is the **trust boundary and the replacement
boundary at once** — whatever a part must be trusted across is exactly what it
can be swapped across. A part that cannot be trusted across its seam, or cannot
be swapped there for a foreign conformer, has not earned its place; and earning
that trust is part of earning extraction — the readiness gate (I-2) carries the
trust-and-replaceability contract, not only boundary-clean, contract-frozen, and
second-consumer. Composability and earned trust are one requirement seen from
two sides. This inverts the industry default of trust-by-origin — a part trusted
because it is ours, or from a trusted vendor — for trust as a property of the
seam, re-earned per boundary, never conferred by lineage. Existing conformers:
the capabilities manifest — declare-what-you-reach, no-manifest-no-load (G-SEC-1)
and trust-labelled context (G-SEC-7); the-factory's tenant model — per-tenant
grants and secrets leased per run (the ratified security-posture model); vendoring as the
replacement mechanism (I-19) over open-standard seams (I-32) a foreign part can
conform to; the per-function authorization switch that turns a seam's trust from
witnessed-dangerous to enforced (I-35). *Origin: owner ruling 2026-08-21
(the-factory as the security-posture model; the
build-for-replacement, earn-your-place stance), surfaced by the
living-off-the-land development-time defenses review; a sharpening of
vendor-don't-share (I-19) and open-standards-at-every-seam (I-32).*
