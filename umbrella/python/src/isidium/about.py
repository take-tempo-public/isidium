"""What isidium is, and where it is developed.

This module ships in the ``isidium`` distribution, which today holds the name while the harness is built in the
open. ``isidium`` is a namespace package: other distributions (``isidium-store`` and its siblings) add their own
modules beside this one.

Run ``python -m isidium.about`` to print a short description.
"""

from __future__ import annotations

__all__ = ["REPOSITORY", "__version__", "describe"]

__version__ = "0.0.1"

REPOSITORY = "https://github.com/take-tempo-public/isidium"


def describe() -> str:
    """Return a one-paragraph description of the project and its development status."""
    return (
        f"isidium {__version__}: a library of interoperable parts with module-swappable seams, "
        "harvested from working projects once they survive real use. "
        f"Early development, in the open at {REPOSITORY}."
    )


if __name__ == "__main__":
    print(describe())
