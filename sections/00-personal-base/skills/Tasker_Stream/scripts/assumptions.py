"""Check a plan's review and keep chat identities out of shared Markdown."""

import re
from pathlib import Path
from uuid import uuid4

from privacy import protect_local


def chat_alias(root: Path, session: str) -> str:
    """Called by the authorized writer after checking the root and session."""
    protect_local(root)
    local = root / "_context/local"
    path = local / "attribution.tsv"
    if path.is_symlink() or (path.exists() and not path.is_file()):
        raise ValueError("expected a regular private attribution file")
    local.mkdir(parents=True, exist_ok=True)
    aliases = {}
    separator = ""
    if path.exists():
        contents = path.read_text(encoding="utf-8")
        if contents and not contents.endswith("\n"):
            separator = "\n"
        for line in contents.splitlines():
            alias, _, uri = line.partition("\t")
            if not re.fullmatch(r"chat-[a-z0-9]+", alias) or not re.fullmatch(
                r"[a-z][a-z0-9+.-]*://(?:sessions|threads)/[A-Za-z0-9._~-]+", uri
            ) or alias in aliases.values() or uri in aliases:
                raise ValueError("resolve invalid or duplicate private chat mappings")
            aliases[uri] = alias
        if session in aliases:
            return aliases[session]
    # Random aliases avoid reusing sequential names after a fresh checkout.
    alias = "chat-" + uuid4().hex[:12]
    if alias in aliases.values():
        raise ValueError("chat alias collision, retry")
    with path.open("a", encoding="utf-8") as stream:
        stream.write(f"{separator}{alias}\t{session}\n")
    return alias


def check_review(path: Path) -> None:
    """Check structure only. The owner must still verify evidence and authority."""
    if path.is_symlink() or not path.is_file():
        raise ValueError(f"expected a regular plan: {path}")
    entries = []
    found = inside = False
    fence = None
    for line in path.read_text(encoding="utf-8").splitlines():
        if fence:
            if line.strip().startswith(fence) and not line.strip().strip(fence[0]):
                fence = None
            continue
        marker = re.match(r"^ {0,3}(`{3,}|~{3,})", line)
        if marker:
            fence = marker[1]
            continue
        if re.match(r"^#{1,2} ", line):
            inside = line.rstrip() == "## Assumptions and conditions"
            if inside and found:
                raise ValueError("duplicate assumptions section")
            found |= inside
        elif inside and line.strip():
            if entries and line.startswith(("  ", "\t")):
                entries[-1] += " " + line.strip()
            else:
                entries.append(line.strip())

    if entries == ["None after review."]:
        return
    if not entries:
        raise ValueError("review required under ## Assumptions and conditions")
    seen = set()
    for entry in entries:
        if re.search(r"://(?:threads|sessions)/", entry):
            raise ValueError("use a private chat alias instead of a session URI")
        match = re.fullmatch(
            r"- ([A-Za-z]+[0-9]+) *\| *(assumption|condition|rule) *\| *"
            r"(human|external|agent|unknown) *\| *(chat-[a-z0-9]+|unknown) *\| *\S.*", entry
        )
        if not match:
            raise ValueError("expected - ID | kind | origin | chat | current effect and evidence, or None after review.")
        if match[1] in seen:
            raise ValueError(f"duplicate item {match[1]}")
        seen.add(match[1])
