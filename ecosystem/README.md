# The ecosystem: how the isidium projects keep each other informed

Every isidium project keeps one small file, `isidium.status.toml`, at the root of its own repository. It says what
the project has decided, what it has open, and what it proposes to the others. Nobody writes into another
project's repository; each project only reads the others' files.

## The file

```toml
schema = 1
project = "isidium-store"            # the project's name
updated = "2026-12-20"               # the day this file was last changed

[[decisions]]                        # what this project has decided that others should know
date = "2026-12-18"
summary = "One sentence."
ref = "docs/decisions/0005.md"       # where the full record is, inside this repository
touches = ["isidium-factory"]        # optional: the projects or parts it affects

[[opens]]                            # what this project has open
id = "0032"
summary = "One sentence."
wants = "research"                   # optional: decision | research | build

[[proposals]]                        # what this project asks of another
to = "isidium-factory"
summary = "One sentence."
ref = "docs/proposals/0001.md"
state = "offered"                    # offered | carried | accepted | declined
```

`status.schema.json` is the schema. `projects.toml` lists the projects and where their files are read from.

## Rules

- **One sentence per entry, with a pointer.** The file is an index, not the record.
- **Public files hold only what is public.** A private project's file is read on its owner's machine and its
  content is never copied into a public page.
- **Each project owns its own file.** A proposal is answered in the addressee's own file, not by editing the
  sender's.

Later the store carries this exchange. The files come first because they need nothing built.
