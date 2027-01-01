"""Check repository Markdown and the project context map without network access."""
from __future__ import annotations

import posixpath
import re
import subprocess
from pathlib import Path, PurePosixPath
from urllib.parse import unquote, urlsplit

INDEX = "context/README.md"
FEATURE_MAP = "context/features/README.md"
LINK = re.compile(r'\[[^\]]*\]\(\s*(?:<([^>]+)>|([^\s)]*))(?:\s+"[^"]*")?\s*\)')
ARABIC = re.compile(r"[\u0600-\u06ff\u0750-\u077f\u08a0-\u08ff\ufb50-\ufdff\ufe70-\ufeff]")


def check(root: Path, files: set[str]) -> list[str]:
    """Check inline file links, context reachability and feature code/test sections."""
    docs = {name for name in files if name.lower().endswith(".md")}
    directories = {str(p) for name in files for p in PurePosixPath(name).parents}
    destinations = files | directories
    errors = []
    graph = {name: set() for name in docs}
    for name in sorted(docs):
        feature = name.startswith("context/features/") and name != FEATURE_MAP
        section = fence = ""
        mapped = set()
        for number, line in enumerate((root / name).read_text(encoding="utf-8-sig").splitlines(), 1):
            location = f"{name}:{number}"
            if ARABIC.search(line):
                errors.append(f"{location}: use English in Markdown")
            marker = line.lstrip()[:3]
            if marker in ("```", "~~~"):
                if not fence or marker == fence:
                    fence = "" if fence else marker
                continue
            if fence:
                continue
            if line.startswith("## "):
                section = line[3:].strip()
            for match in LINK.finditer(re.sub(r"`[^`]*`", "", line)):
                href = match[1] or match[2]
                url = urlsplit(href)
                if url.scheme or url.netloc:
                    continue
                path = unquote(url.path)
                target = posixpath.normpath(posixpath.join(posixpath.dirname(name), path)) if path else name
                if not href or target not in destinations:
                    errors.append(f"{location}: broken local link {href!r}")
                    continue
                if target in docs:
                    graph[name].add(target)
                if target in files and section == "Code" and target.startswith(("backend/src/", "frontend/src/")):
                    mapped.add(section)
                if target in files and section == "Tests" and target.startswith(("backend/tests/", "frontend/scripts/")):
                    mapped.add(section)
        if feature:
            for missing in sorted({"Code", "Tests"} - mapped):
                errors.append(f"{name}:1: missing file link under ## {missing}")

    for required in (INDEX, FEATURE_MAP):
        if required not in docs:
            errors.append(f"{required}:1: missing index")
    seen = set()
    pending = [INDEX]
    while pending:
        current = pending.pop()
        if current in seen:
            continue
        seen.add(current)
        pending.extend(
            target for target in graph.get(current, set())
            if target.startswith("context/") and (
                not current.startswith("context/archive/") or target.startswith("context/archive/")
            )
        )
    for name in sorted(docs):
        if name.startswith("context/") and name not in seen:
            errors.append(f"{name}:1: unreachable from {INDEX}")
        if name.startswith("context/features/") and name != FEATURE_MAP and name not in graph.get(FEATURE_MAP, set()):
            errors.append(f"{name}:1: missing from feature map")
    return errors


def main() -> int:
    """Include new, non-ignored files as well as tracked files in the working tree."""
    root = Path(__file__).resolve().parents[1]
    listing = subprocess.check_output(
        ["git", "ls-files", "-z", "--cached", "--others", "--exclude-standard"], cwd=root
    )
    files = {name for name in listing.decode().split("\0") if name and (root / name).is_file()}
    errors = check(root, files)
    for error in errors:
        print(error)
    if not errors:
        print(f"Context checks passed for {sum(f.lower().endswith('.md') for f in files)} Markdown files.")
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
