<!-- provenance: schema=1 project=isidium generated_at=2026-08-11 status=draft-0 -->

# isidium

**A library of interoperable parts with module-swappable seams, harvested from
working projects once they survive real use.**

Isidium is the extraction target of an ecosystem of working systems (sartor,
spolia, and successors). Practice is established in those projects; recurring
friction elevates it to enforcement; enforcement is tuned against real use; only
then is it extracted here as a versioned, composable, vendorable part
(Establish → Enforce → Tune → Extract). Nothing here is built "reusable-first."

The system is deeply modular and composable: every part presents one face to a
composer (the *seam grammar*), whether the part is deterministic or
probabilistic (the *probabilistic port*). Prototyping happens in Python and
TypeScript; core libraries move to Rust as contracts freeze. The whole system is
reachable through a composable API that consumers adopt piecewise.

## Status

**Early development, in the open.** The design record came first and is still
the larger half of this repository; the code is beginning. Parts are built in
Python first and in Rust for speed and security, against one language-neutral
contract per part, for Linux containers.

| Where | What |
|---|---|
| [`docs/`](docs/README.md) | The design record: [grounding](docs/grounding.md), [vision](docs/vision.md), [principles](docs/principles.md), [architecture](docs/architecture/overview.md) |
| `registry/` | The one list of every part: name, home repository, status |
| `templates/` | The skeleton a part follows, and the release workflow each repository copies |
| `ecosystem/` | How the isidium projects keep each other informed: the status-file format |
| [`parts/`](parts/README.md) | One folder per part: its contract, its Python implementation, its Rust implementation |
| `umbrella/` | The `isidium` package and crate: the one command and name over the parts |
| `tools/` | Repository tooling |

The store, the signing service and the build line are developed today at
[isidium-factory](https://github.com/take-tempo-public/isidium-factory).

Licensed under the GNU Affero General Public License, version 3 or later
([`LICENSE`](LICENSE)).

## Privacy boundary

This repository is developed in the open at `take-tempo-public/isidium`.
Nothing tracked here may contain personal data, raw captures, secrets, or
private material from the source projects. The `private/` directory is
git-ignored and is the only sanctioned local home for such material. Source
projects are cited by reference (`project:relative/path`), never copied
wholesale.
