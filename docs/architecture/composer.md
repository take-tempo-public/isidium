<!-- provenance: schema=1 project=isidium generated_at=2026-08-11 status=exploration-draft origin=owner-design-idea-2026-08-11 -->

> **Purpose:** the composer/configurator design — fractal composition plus a standalone wizard that composes a manifest and builds or imports a kit.
> **Audience:** the owner, collaborating agents, contributors.
> **Authoritative for:** the composer direction and its seven commitments — `[decided]` 2026-08-11, decision record `../process/decisions/0002-composer-direction.md`. Field-level schema design is the open successor work.
> **Status:** decided-direction, draft-0 detail. Originally an exploration draft; ratified with the prior-art amendment below as draft design law.

# The composer: fractal composition + a configurator

## The idea as stated (owner, 2026-08-11)

1. **Isidium is composable of composable systems, each composable within.**
   Wiki, embeddings (with options scaled to project size/scope), learnings,
   long-term compression, prompt-compression and optimization, governance,
   hooks, skills — each a system a consumer can take, and each internally
   composed of swappable parts.
2. **A small standalone configurator.** Installed as its own release, it
   walks the user through a wizard of what they might want, composes a
   manifest, and emits **a single command** that either builds a starter kit
   for a new project or imports into an existing (brownfield) one — and
   generates API documentation scoped to that local project's selection.

## Why this fits what we already have

- **The fractal is already latent in the seam grammar.** A part-manifest
  that composes at the library level composes at the system level too: a
  "system" (memory, governance) is just a part whose surface is itself a
  composition of parts, each with its own manifest. Nothing new is needed in
  the grammar — what is new is the commitment that **manifests nest**, and
  that a composed system exposes one derived manifest (its capabilities the
  union of its children's, its cost the sum, its maturity the minimum).
  That derivation rule is the design work.
- **The embeddings-scaled-by-project-size example is already proven in the
  field.** The memory investigation found the same substrate running
  brute-force cosine over a numpy sidecar in both canaries — right for their
  size — with the substrate's injected-embedder seam explicitly designed so
  a bigger consumer swaps in a bigger backend. "Options scaled to
  size/scope" = named wiring profiles over one contract (small: lexical
  only; medium: + static-embedding sidecar; large: + served vector store).
  The corpus's friction-ladder finding (levels 0–3, cost proportional to
  proven value, unrecognized degrades to catch-all) is the shape for these
  profiles.
- **The wizard is the composer made user-facing — and it answers the
  selection tax.** The registry's known scaling risk is that many parts
  degrade *selection*. A wizard whose questions are about the user's
  situation (project size, languages, what exists already, privacy posture)
  rather than about parts is precisely the discriminative routing layer the
  research says the library needs — for humans. The manifest it emits is the
  routing decision, recorded.
- **The single command is the scaffold kit, grown up.** The harvested
  new-project kit already gates the irreversible decisions first and refuses
  rather than warns; its port wants a pure `plan()` returning a typed action
  list plus an `apply()` with an injected confirmer. The configurator is
  exactly that: wizard → manifest → `plan` (visible, diffable) → `apply`.
  Brownfield import is the same flow with a non-empty starting state — which
  makes **plan-before-apply non-negotiable** (you are diffing against
  someone's existing project).
- **Per-project API docs fall out of the manifest.** If every part carries
  its docs fragment (and an llms.txt fragment), the composed project's
  documentation is a deterministic render over the manifest — the machine-
  twin discipline (structured data → deterministic rendering; citations from
  real records) already harvested. The docs update when the manifest does,
  because they are a projection of it.
- **The configurator is itself an isidium part** — small, standalone,
  versioned, with its own manifest, contract (`plan` is pure; `apply` is
  gated), and doubles (a fake filesystem for testing composition). It
  dogfoods the grammar it serves and is a strong candidate early consumer:
  it exercises manifests, capabilities, vendoring, and doc-projection
  without needing the deep pillars finished.

## Design commitments this implies (draft, for review)

1. **Manifests nest; composition derives.** A composed system's manifest is
   computed from its children by stated rules (capabilities: union; cost:
   sum with per-invocation vs per-install distinguished; maturity: min;
   reach: intersection). A human never hand-maintains a derived manifest.
2. **Profiles, not option matrices.** Each system ships a small set of named
   wiring profiles (the size/scope options) rather than free-form flags —
   the tested combinations are the offered combinations. Untested
   combinations are constructible but labeled unsupported (claims
   discipline).
3. **Wizard asks about the situation, not the parts.** Project size,
   languages, greenfield/brownfield, privacy posture, existing tooling. The
   mapping from answers to parts is data (a routing table in the registry),
   not wizard code.
4. **Plan/apply with a visible diff.** Greenfield: plan is the tree to
   create. Brownfield: plan is a diff against the existing project, applied
   only through the normal gates. The configurator never edits outside what
   the plan showed (the guard-at-intent-and-effect shape).
5. **The manifest is the durable artifact.** The answers file / composed
   manifest is committed to the consumer's project; re-running the
   configurator against a newer isidium release diffs old manifest → new
   plan (this is where the vendor re-sync mechanism from Q-X6 lives — the
   configurator is its natural home).
6. **Docs are a projection.** `docs/` fragments + llms.txt composed
   deterministically from the manifest at apply time and at every update.

## Open questions raised (feeding the register after review)

- The **derivation rules** for nested manifests (esp. maturity and cost —
  is a composed system's maturity really the min of its children?).
- **Brownfield conflict policy**: what does the configurator do when the
  target project already has a divergent copy of a part (the cruft/drift
  problem)? Candidate: the plan surfaces it as a conflict, never merges
  silently (conflict-as-signal applied to scaffolding).
- **Where the wizard state lives**: the answers file's schema is a record
  format — schema before tool applies (a one-page spec + version field
  before the wizard ships).
- **How the routing table is tested**: the combination matrix is the
  configurator's statistical surface — per-profile CI, not per-combination.
- Whether the configurator subsumes the new-project kit and the seed
  (item 0010's unification) — likely yes; they become its `plan` templates.

## Amendment 2026-08-11: prior-art survey landed (see `composer-prior-art.md`)

The survey confirms the direction and sharpens the commitments:

1. **Kind-dispatched updates (the Q-X6 answer).** Three mechanisms by what
   the artifact *is*: substrates → versioned import + two-phase part-authored
   migrations (Nx model); kits → answers-file three-way merge preserving
   intentional divergence (Copier model); generated files → unconditional
   regeneration, never merged (projen model, scoped to generated files
   only). Underneath all three, **`isidium check` ships first** — a
   cruft-style CI drift gate; detection is ~10% of the work for most of the
   value. `kind` therefore joins the part manifest, because it determines
   the update mechanism.
2. **Selection before configuration, frozen.** Nix's collapse mode (config
   values selecting modules → untraceable infinite recursion) fixes commitment
   3's shape: the part-selection graph is computed and frozen before any
   option value is evaluated; options may be conditional on *answers*, parts
   may never be selected by evaluated *configuration*.
3. **Fractal namespace, flat composition.** Terraform's rule: nest the
   option namespace (`embeddings.index.size`), keep the composition tree one
   level deep with dependency inversion at the root manifest. Fractal ≠
   deeply nested.
4. **Symbolic placement targets** (shadcn's `@ui/`…`~/` resolved by project
   config) are the brownfield mechanism; **refuse-and-print-manual-
   instructions is a first-class outcome** (astro add); AST/structured
   patches only, never string templates (magicast/Kustomize vs Helm).
5. **Presets are the tested surface.** Supported presets get exhaustive CI;
   arbitrary combinations get pairwise CI plus an explicit
   "untested combination" warning at generation time — claims discipline
   applied to the option matrix. Admission axioms (t3's move) live in the
   manifest as `contract`/`maturity` gating, upstream of any wizard UI.
6. **Two artifacts:** the authored part manifest (now incl. `kind`, split
   dep axes, typed conditional options, symbolic targets, declared side
   effects, version-gated migrations, ordered doc links) and the generated
   committed project record (`isidium.lock`: ordered array, per-part
   registry/version/rendered-commit/options/content-hash, never hand-edited,
   explicit owned/generated boundary).
7. **Docs as projections, three layers:** HELP.md scoped to selected parts
   (Spring's shape, with version-pinned links validated by `check`),
   llms.txt from the same data, and the per-project API reference as a
   projection of the resolved option tree (Nix's options-manual move) —
   with agent doc access scoped to the project's declared registries
   (shadcn-MCP's move).

The failure-mode catalog (fifteen named modes, each with the tool that
exhibited it and the guard) lives in the companion doc §5.
