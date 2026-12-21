# Part template

The skeleton every part of isidium follows, whether it lives in this repository under `parts/<part>/` or in a
sister repository of its own. Copy this folder, rename, and work down the checklist.

```
<part>/
  contract/   schemas, operations and the conformance corpus, as language-neutral data
  python/     the Python implementation: distribution isidium-<part>, import isidium.<part>
  rust/       the Rust implementation: crate isidium-<part>, lib isidium_<part>
```

## Checklist

1. **Register it.** Add a row to `registry/parts.toml` in the isidium repository: name, one-sentence summary, home
   repository, status. This is the one list of parts.
2. **Start with the contract.** Put the part's data shapes (JSON Schema), its operations (one JSON Schema per
   operation) and its first conformance cases in `contract/`. An implementation is conformant when it passes them.
3. **Python first.** `python/pyproject.toml` from the template here. Never ship `isidium/__init__.py`: `isidium`
   is a namespace shared by every part. Only the umbrella installs the `isidium` command; a part's own command is
   `isidium-<part>`, which the umbrella runs.
4. **Rust when the contract has settled.** `rust/Cargo.toml` from the template here. The Rust core must pass the
   same conformance cases as the Python it replaces; it arrives inside the Python package piece by piece.
5. **Use other parts only through their public interfaces.**
6. **Publish the same way everywhere.** Copy `templates/workflows/release.yml` into the home repository and register
   it as the trusted publisher for the part's names. (PyPI ties a publisher to a workflow file in the publishing
   repository, so this workflow is copied, not called.)
7. **Run the shared identity check.** Call `take-tempo-public/isidium/.github/workflows/identity.yml` from the home
   repository's CI, with the organization's `IDENTITY_CHECK_KEY` secret.
8. **Keep a status file.** `isidium.status.toml` at the repository root, in the format in `ecosystem/`. It is how
   the other projects learn what this one has decided and what it needs.
9. **Linux containers only.** Builds and releases target Linux containers.
10. **Licence.** AGPL-3.0-or-later.
