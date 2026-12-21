"""The identity check: fail if a tracked file or a commit message contains a forbidden private term.

Usage:  IDENTITY_CHECK_KEY=<key> python3 tools/identity_check.py [REPO_DIR]     (default: the current directory)

The forbidden terms are not written here. Each is stored as an HMAC-SHA256, under a secret key, of a lower-cased
word or of two adjacent words. Without the key the digests cannot be matched against guesses, so this file can sit
in a public repository. The key is a GitHub Actions secret, IDENTITY_CHECK_KEY; on the owner's machine it is read
from the environment or from the git-ignored file private/identity-check.key.

Where there is no key (a pull request from a fork, a contributor's machine) the check says so and passes: it
cannot run, and the maintainers' run on the merged commit still will.

The check reads every tracked text file once, digests each distinct word and adjacent pair, and reports the file
and line of any match. In GitHub Actions it also reads the commit messages and author fields of a push.

To forbid a new term (owner only): lower-case it, reduce it to its letters-and-digits words (one word, or two
adjacent words joined by one space), and add  hmac_sha256(key, term)  to FORBIDDEN.
"""

from __future__ import annotations

import hashlib
import hmac
import json
import os
import re
import subprocess
import sys
from pathlib import Path

FORBIDDEN = frozenset(
    {
        "16a6c1802e34f84f8593ecf3d7a9fd92d911ffcc1a3db65fcbf171a75d510a01",
        "3a5ad1f81188438163d62e24b5b8072f1331ab67096079aa7d38156b181ba560",
        "7edaebe99cc68b12312f698204f7b851e0f6cbaf73f51a810e612d66cdda5ebc",
        "83bbe7d58dea314ff52feca08bdc32184556192aa2528651fefa9cef7f29be11",
        "8d297974c9bcc110d3150f4a6657f92f80f4638af74ee2a07afee31649562b17",
        "b8558f4df7270e4025b0d4ad44a7f490554f6963569247c0d997e77aa7c38e6b",
        "d02df31ff1b10bbfc841efaf4c59278ce8eaf6c0dfd7d260b3669138b420cb30",
    }
)
WORD = re.compile(r"[a-z0-9]+")


def load_key(repo: Path) -> bytes | None:
    value = os.environ.get("IDENTITY_CHECK_KEY", "").strip()
    if not value:
        local = repo / "private" / "identity-check.key"
        value = local.read_text(encoding="ascii").strip() if local.is_file() else ""
    return value.encode() if value else None


def terms(words: list[str]) -> set[str]:
    """Every distinct word and adjacent pair, so each is digested once per text however often it repeats."""
    return set(words) | {f"{a} {b}" for a, b in zip(words, words[1:])}


def hits_in(text: str, key: bytes) -> set[str]:
    found = terms(WORD.findall(text))
    return {term for term in found if hmac.new(key, term.encode(), hashlib.sha256).hexdigest() in FORBIDDEN}


def scan_file(path: Path, key: bytes) -> list[int]:
    """Line numbers in `path` that contain a forbidden term; empty for binary or clean files."""
    try:
        text = path.read_text(encoding="utf-8").lower()
    except (UnicodeDecodeError, OSError):
        return []
    hits = hits_in(text, key)
    if not hits:
        return []
    # Only a file that matched is read a second time, line by line, to say where. A pair may straddle a line
    # break, so each line is checked together with the last word of the line before it.
    lines: list[int] = []
    previous: list[str] = []
    for number, line in enumerate(text.splitlines(), start=1):
        words = WORD.findall(line)
        if terms(previous[-1:] + words) & hits:
            lines.append(number)
        previous = words or previous
    return lines


def pushed_commits() -> list[tuple[str, str]]:
    """(short id, text) for each commit in the push that triggered this run; empty outside GitHub Actions."""
    event_path = os.environ.get("GITHUB_EVENT_PATH", "")
    if not event_path or not Path(event_path).is_file():
        return []
    event = json.loads(Path(event_path).read_text(encoding="utf-8"))
    out = []
    for commit in event.get("commits", []):
        people = " ".join(
            str(commit.get(role, {}).get(field, "")) for role in ("author", "committer") for field in ("name", "email")
        )
        out.append((str(commit.get("id", ""))[:7], f"{commit.get('message', '')} {people}".lower()))
    return out


def main() -> int:
    repo = Path(sys.argv[1] if len(sys.argv) > 1 else ".").resolve()
    key = load_key(repo)
    if key is None:
        print("identity check: skipped (no key available here; it runs where the key is)")
        return 0
    listed = subprocess.run(
        ["git", "-C", str(repo), "ls-files", "-z"], check=True, capture_output=True
    ).stdout.decode().split("\0")
    failed = False
    for name in filter(None, listed):
        for number in scan_file(repo / name, key):
            print(f"{name}:{number}: forbidden private term")
            failed = True
    for short, text in pushed_commits():
        if hits_in(text, key):
            print(f"commit {short}: forbidden private term in its message or author fields")
            failed = True
    print("identity check: FAILED" if failed else "identity check: clean")
    return 1 if failed else 0


if __name__ == "__main__":
    raise SystemExit(main())
