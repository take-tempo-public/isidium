"""Build the name-holding packages for the parts in registry/parts.toml, plus the umbrella in umbrella/python/.

Usage (Linux, uv on PATH):  python3 build_placeholders.py [OUT_DIR]

Each part becomes a tiny distribution `isidium-<part>` 0.0.1 that ships one module, `isidium/<part>/about.py`,
inside the shared `isidium` namespace. No distribution ships `isidium/__init__.py` or `isidium/<part>/__init__.py`,
so a placeholder can never shadow the real part, and the real part's first release (a higher version under the same
name) simply replaces it. Projects are rendered into a temporary directory; only the built files land in OUT_DIR.
"""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
import tomllib
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
UMBRELLA_DIR = ROOT / "umbrella" / "python"
VERSION = "0.0.1"
UMBRELLA = "https://github.com/take-tempo-public/isidium"

PYPROJECT = """\
[build-system]
requires = ["hatchling>=1.25"]
build-backend = "hatchling.build"

[project]
name = "isidium-{part}"
version = "{version}"
description = {summary_toml}
readme = "README.md"
requires-python = ">=3.12"
license = "AGPL-3.0-or-later"
license-files = ["LICENSE"]
dependencies = []
classifiers = ["Development Status :: 1 - Planning", "Programming Language :: Python :: 3"]

[project.urls]
Homepage = "{umbrella}"
Source = "{home}"

[tool.hatch.build.targets.wheel]
only-include = ["src/isidium/{part}/about.py"]
sources = ["src"]

[tool.hatch.build.targets.sdist]
include = ["src/isidium/{part}/about.py", "README.md", "LICENSE", "pyproject.toml"]
"""

ABOUT = '''\
"""What isidium-{part} is, and where it is developed. Run ``python -m isidium.{part}.about``."""

__all__ = ["HOME", "SUMMARY", "__version__", "describe"]

__version__ = "{version}"
SUMMARY = {summary_py}
HOME = "{home}"


def describe() -> str:
    """Return a one-paragraph description of this part and its development status."""
    return f"isidium-{part} {{__version__}}: {{SUMMARY}} This release holds the name; see {{HOME}}."


if __name__ == "__main__":
    print(describe())
'''

README = """\
# isidium-{part}

{summary}

**Status: {status_line}** This release holds the name for a part of
[isidium]({umbrella}), a library of interoperable parts with swappable seams. Its home is <{home}>. It ships one
module:

```sh
pip install isidium-{part}
python -m isidium.{part}.about
```

Licensed under the GNU Affero General Public License, version 3 or later (`AGPL-3.0-or-later`).
"""


def render(part: str, row: dict[str, str], root: Path) -> Path:
    project = root / f"isidium-{part}"
    module_dir = project / "src" / "isidium" / part
    module_dir.mkdir(parents=True)
    fields = {
        "part": part,
        "version": VERSION,
        "umbrella": UMBRELLA,
        "home": row["home"],
        "summary": row["summary"],
        "status_line": "not started yet." if row["status"] == "held" else "in development.",
        "summary_toml": '"' + row["summary"].replace('"', '\\"') + '"',
        "summary_py": repr(row["summary"]),
    }
    (project / "pyproject.toml").write_text(PYPROJECT.format(**fields), encoding="utf-8", newline="\n")
    (module_dir / "about.py").write_text(ABOUT.format(**fields), encoding="utf-8", newline="\n")
    (project / "README.md").write_text(README.format(**fields), encoding="utf-8", newline="\n")
    shutil.copyfile(UMBRELLA_DIR / "LICENSE", project / "LICENSE")
    return project


def main() -> int:
    out = Path(sys.argv[1]).resolve() if len(sys.argv) > 1 else HERE / "dist"
    out.mkdir(parents=True, exist_ok=True)
    parts = tomllib.loads((ROOT / "registry" / "parts.toml").read_text(encoding="utf-8"))["parts"]
    parts = {name: row for name, row in parts.items() if "pypi" in row["registries"]}
    with tempfile.TemporaryDirectory() as tmp:
        projects = [UMBRELLA_DIR] + [render(part, row, Path(tmp)) for part, row in parts.items()]
        for project in projects:
            subprocess.run(["uv", "build", "--quiet", "--out-dir", str(out), str(project)], check=True)
    print(f"built {len(projects)} distributions into {out}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
