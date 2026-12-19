"""Keep a plan root's private directory out of the surrounding repository."""

import os
import re
import subprocess
from pathlib import Path

LOCAL = "_context/local"
MARKERS = {".git", ".jj", ".hg", ".svn", ".bzr", "_darcs", ".fslckout", "_FOSSIL_", ".sl"}


def empty_root(root: Path) -> bool:
    return not root.exists() or all(
        item.name in MARKERS or item.name in {".gitignore", ".hgignore"} for item in root.iterdir()
    )


def run(repo, *command, allowed=(0,)):
    result = subprocess.run(command, cwd=repo, env=dict(os.environ, HGPLAIN="1", LC_ALL="C"),
                            capture_output=True, text=True)
    if result.returncode not in allowed:
        raise ValueError(result.stderr.strip() or f"cannot check {LOCAL} with {command[0]}")
    return result


def protect_local(root: Path, *, setup=False) -> None:
    """Only initialization installs a rule. All other checks are read-only."""
    root = root.resolve()
    for repo in (root, *root.parents):
        markers = {name for name in MARKERS if (repo / name).exists()}
        if ".git" in markers and (repo / ".git").is_dir() and not (repo / ".git/HEAD").is_file():
            markers.remove(".git")
        if markers:
            break
    else:
        return

    local = (root / LOCAL).relative_to(repo).as_posix()
    if markers == {".sl"}:
        if run(repo, "sl", "status", "-macd", "--", "path:" + local).stdout:
            raise ValueError(f"Sapling tracks files in {LOCAL}")
        ignore = root / ".gitignore"
        rule = f"/{LOCAL}/"

        def ignored():
            output = run(repo, "sl", "debugignore", "--", local).stdout
            return output.startswith(f"{local}: ignored ")

    elif markers == {".hg"}:
        if run(repo, "hg", "status", "-macd", "--", "path:" + local).stdout:
            raise ValueError(f"Mercurial tracks files in {LOCAL}")
        ignore = repo / ".hgignore"
        rule = f"regexp:^{re.escape(local)}(/|$)"

        def ignored():
            output = run(repo, "hg", "debugignore", "--", local).stdout
            return output.startswith(f"{local} is ignored\n")

    elif markers <= {".git", ".jj"}:
        git = ["git"]
        if ".jj" in markers:
            # Never snapshot unignored files while checking the current revision.
            jj = ["jj", "--ignore-working-copy"]
            if run(root, *jj, "file", "list", "--", LOCAL).stdout:
                raise ValueError(f"Jujutsu tracks files in {LOCAL}")
            if ".git" not in markers:
                store = run(repo, *jj, "git", "root").stdout.strip()
                git += [f"--git-dir={store}", f"--work-tree={repo}"]
        if ".git" in markers and run(root, "git", "ls-files", "--", LOCAL).stdout:
            raise ValueError(f"Git tracks files in {LOCAL}")
        ignore = root / ".gitignore"
        rule = f"/{LOCAL}/"

        def ignored():
            return run(repo, *git, "check-ignore", "-q", "--no-index", "--", local + "/",
                       allowed=(0, 1)).returncode == 0

    else:
        raise ValueError(f"verify {LOCAL}/ manually with the project's VCS ({', '.join(sorted(markers))})")

    if ignored():
        return
    if setup:
        if ignore.is_symlink():
            raise ValueError(f"cannot append to symlink: {ignore}")
        with ignore.open("a", encoding="utf-8") as stream:
            if stream.tell():
                stream.write("\n")
            stream.write(rule + "\n")
        if ignored():
            return
    raise ValueError(f"exclude {LOCAL}/ in {ignore} with {rule}")
