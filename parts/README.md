# Parts

Each part of isidium is one self-contained folder, so it can be read, tested and, if it ever must, split out alone:

```
parts/<part>/
  contract/   the source of truth: schemas, operations and the conformance corpus, as language-neutral data
  python/     the Python implementation, published to PyPI as isidium-<part> (import isidium.<part>)
  rust/       the Rust implementation, published to crates.io as isidium-<part> (lib isidium_<part>)
```

Rules that hold for every part:

- **The contract comes first.** Python models and Rust types are generated from `contract/`; neither language is
  the definition. An implementation is conformant when it passes the contract's corpus, and a seam counts as
  swappable only when a second implementation passes the same corpus.
- **One name per registry.** A part with both implementations still has one PyPI name and one crate name. The
  Python reference stays as the oracle; the Rust core arrives inside the same Python package, piece by piece, as a
  private native module.
- **Calls cross languages in one direction in-process.** Python may call Rust in-process. Rust reaches Python only
  across a process or service boundary. Commands go through the `isidium` umbrella, which runs `isidium-<part>`
  from PATH, so a caller never needs to know a part's language.
- **Parts use each other only through their public interfaces.**
- **No distribution ships `isidium/__init__.py`.** `isidium` is a namespace shared by every part.

A folder appears here when a part has something real in it. Names held on the registries for parts that are not
here yet are built by `tools/reserve/`.
