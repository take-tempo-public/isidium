<!-- provenance: schema=1 project=isidium generated_at=2026-08-11 status=decided -->

# 0002 — `[decided]` The composer: direction, scope, and build order

> **Assumes:** the reader knows the seam grammar (`../../architecture/overview.md`) and the composer exploration (`../../architecture/composer.md` + `composer-prior-art.md`).
> **Descends from:** the owner's design idea (2026-08-11), the prior-art survey (item 0012), the pin-tax finding (`../../architecture/memory.md` §5).
> **Expected reader:** the owner; contributors building the composer workstream.
> **Does not cover:** the manifest schema's field-level design (next work), the wizard UX, or extraction sequencing (D-5 remains open).
> **Status:** decided 2026-08-11 (owner ratification, three questions).

## The pressure

Isidium needs a front door: a way for a consumer to select, configure, and
import parts without reading the whole library — and a mechanical answer to
drift between the library and its consumers (Q-X6). The prior-art survey
showed every existing tool solves a slice; none solves the vendored-kit +
versioned-substrate hybrid isidium's evidence demands.

## Decided

1. **The composer direction is adopted.** Fractal composition — manifests
   nest, with derivation rules for composed systems — plus a standalone
   configurator: wizard → committed manifest → plan/apply with visible
   diffs → per-project docs as projections. The **seven commitments** in
   `composer.md`'s 2026-08-11 amendment are draft design law: kind-dispatched
   updates; selection frozen before configuration; flat composition with a
   fractal option namespace; symbolic placement targets with
   refuse-and-print-manual-instructions as a first-class outcome; presets as
   the tested surface (pairwise CI + explicit untested-combination warnings
   beyond them); the two-artifact split (authored part manifest / generated
   committed lock); docs generated as projections of the manifest and
   resolved option tree.
2. **The configurator subsumes kit unification** (item 0010): the
   new-project kit, the python seed, and the doc templates become the
   configurator's plan templates — one flow, not two. Item 0010 closes as
   superseded; its requirements travel into the composer workstream.
3. **Build order: check + schema first.** The manifest/lock schema is
   specified before any tool (schema before tool), and `isidium check` — the
   drift-detection gate — ships before any merge engine or wizard. The
   wizard is one producer of the manifest among several, added later.

## Deliberately not decided here

Extraction sequencing (D-5) — the composer does not jump the queue ahead of
the provenance kit; the schema work proceeds in parallel with, not instead
of, the first extraction. The wizard's UX. Whether the configurator also
becomes the vendor-event recorder for SLSA purposes (likely, per the OpenSSF
plan, but that lands with the schema design).

## The firebreak

If the manifest schema's field-level design shows the seven commitments
over-constrain (e.g. kind-dispatch proves insufficient for a real part, or
the derivation rules for nested maturity prove wrong), the specific
commitment is amended by a dated entry here — not silently diverged from.
