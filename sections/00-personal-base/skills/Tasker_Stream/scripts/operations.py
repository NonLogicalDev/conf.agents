"""Read current work, manage individual plans and inspect Git worktrees."""

import os
import re
import subprocess
from pathlib import Path
from urllib.parse import quote, unquote, urlsplit

import plan
from assumptions import chat_alias, check_review


def add_commands(commands):
    status = commands.add_parser("status", help="show active plans and next actions")
    status.add_argument("root", type=Path)
    status.add_argument("--all", action="store_true", help="include inactive plans")

    plans = commands.add_parser("plan").add_subparsers(dest="action", required=True)
    check = plans.add_parser("check", help="validate the assumptions and conditions in one plan")
    check.add_argument("source", type=Path)
    alias = plans.add_parser("chat", help="get or create a private alias for this owner session")
    alias.add_argument("root", type=Path)
    alias.add_argument("--owner-thread")
    create = plans.add_parser("create", help="add a numbered plan to a theme")
    create.add_argument("group", type=Path)
    create.add_argument("description")
    create.add_argument("--status", default="active", choices=plan.ACTIVE_STATUSES)
    move = plans.add_parser("move", help="move a plan and update relative Markdown links")
    move.add_argument("source", type=Path)
    move.add_argument("status", choices=plan.ALL_STATUSES)
    move.add_argument("--dry-run", action="store_true")

    trees = commands.add_parser("worktree").add_subparsers(dest="action", required=True)
    listing = trees.add_parser("list", help="inspect the current Git checkout and linked worktrees")
    refresh = trees.add_parser("refresh", help="save a private Git snapshot in the plan root")
    for parser in (listing, refresh):
        parser.add_argument("root", type=Path)
    for parser in (create, move, refresh):
        parser.add_argument("--owner-thread")


def status(root, include_all):
    plan.existing_directory(root)
    for group in sorted(root.iterdir()):
        if group.name.startswith((".", "_")) or group.is_symlink() or not group.is_dir():
            continue
        if not plan.looks_like_group(group):
            continue
        print(group.name)
        for folder in plan.ALL_STATUSES if include_all else ("active",):
            if (group / folder).is_symlink():
                continue
            for path in sorted((group / folder).glob("plan-*.md")):
                if path.is_symlink() or not path.is_file():
                    continue
                print(f"  {folder}/{path.name}")
                for line in path.read_text(encoding="utf-8").splitlines():
                    if re.match(r"^(?:- )?(?:blocked|blocker|next action|next):", line, re.I):
                        print("    " + line)
        for name in ("STATE.md", "EXEC_STATE.md"):
            state = group / name
            if state.is_file() and not state.is_symlink():
                for line in state.read_text(encoding="utf-8").splitlines():
                    if line.strip() and not line.startswith("#"):
                        print("  " + line)
                break


def writable_group(group, owner_thread):
    if group.is_symlink() or not group.is_dir() or not plan.looks_like_group(group):
        raise ValueError(f"expected an existing theme: {group}")
    if group.name.startswith((".", "_")):
        raise ValueError("select a theme outside owner support files")
    plan.require_owner(group.parent, owner_thread)
    for folder in plan.ALL_STATUSES:
        if (group / folder).is_symlink():
            raise ValueError(f"refusing a linked status folder: {group / folder}")


def create_plan(group, description, status, owner_thread):
    group = group.absolute()
    writable_group(group, owner_thread)
    description = plan.validate_description(description)
    path = plan.next_plan_path(group, description, status)
    path.parent.mkdir(exist_ok=True)
    with path.open("x", encoding="utf-8") as out:
        out.write(plan.plan_contents(description, status))
    return path


# Only rewrite inline destinations and reference definitions. Preserve link titles,
# fragments and queries, and leave examples inside code spans and fences alone.
LINK = re.compile(r"(?P<prefix>\]\(\s*|^[ ]{0,3}\[[^\]\n]+\]:[ \t]*)(?P<url><[^>\n]+>|[^\s)]+)")
STATUS = re.compile(r"^([ \t]*(?:-[ \t]*)?(?:status:|\*\*status:\*\*)[ \t]*)([\w-]+)", re.I)


def moved_text(path, source, target, text):
    def replace(match):
        raw = match["url"]
        angle = raw.startswith("<") and raw.endswith(">")
        url = raw[1:-1] if angle else raw
        if url.startswith(("/", "#", "?")) or ":" in url.split("/")[0]:
            return match[0]
        parts = urlsplit(url)
        if Path(os.path.normpath(path.parent / unquote(parts.path))) != source:
            return match[0]
        replacement = quote(os.path.relpath(target, path.parent)) + url[len(parts.path):]
        if angle:
            replacement = "<" + replacement + ">"
        return match["prefix"] + replacement

    result = []
    fence = None
    updated_status = False
    for line in text.splitlines(keepends=True):
        marker = re.match(r"^ {0,3}(\x60{3,}|~{3,})", line)
        if fence:
            if line.strip().startswith(fence) and not line.strip().strip(fence[0]):
                fence = None
        elif marker:
            fence = marker[1]
        elif not line.startswith(("    ", "\t")):
            if path == source and not updated_status and STATUS.match(line):
                line = STATUS.sub(lambda m: m[1] + target.parent.name, line, count=1)
                updated_status = True
            chunks = re.split(r"(\x60+[^\x60\n]+\x60+)", line)
            line = "".join(chunk if i % 2 else LINK.sub(replace, chunk) for i, chunk in enumerate(chunks))
        result.append(line)
    return "".join(result)


def move_plan(source, status, owner_thread, dry_run=False):
    source = source.absolute()
    group = source.parent.parent
    if source.parent.name not in plan.ALL_STATUSES or not plan.PLAN_PATTERN.fullmatch(source.name):
        raise ValueError("expected a numbered plan inside a status folder")
    if source.is_symlink() or not source.is_file():
        raise ValueError(f"expected a regular plan: {source}")
    writable_group(group, owner_thread)
    if status == "completed":
        check_review(source)
    target = group / status / source.name
    if target == source:
        return source
    if target.exists() or target.is_symlink():
        raise ValueError(f"destination already exists: {target}")

    original_source = source.read_bytes()
    changes = {}
    for path in group.parent.rglob("*.md"):
        if path.is_symlink() or not path.is_file() or path == group.parent / plan.LOCAL_REGISTER:
            continue
        original = path.read_bytes().decode("utf-8")
        revised = moved_text(path, source, target, original)
        if original != revised:
            changes[path] = (original, revised)
    if dry_run:
        for path in changes:
            print(f"Would update {path}")
        return target

    if any(path.is_relative_to(group.parent / "_context/local") for path in changes):
        plan.protect_local(group.parent)
    target.parent.mkdir(exist_ok=True)
    # Create the destination exclusively. Keep the original until every link is written.
    with target.open("xb") as out:
        try:
            out.write(original_source)
        except OSError:
            target.unlink()
            raise
    written = []
    try:
        target.chmod(source.stat().st_mode & 0o777)
        for path, (original, revised) in changes.items():
            if path.read_bytes() != original.encode():
                raise ValueError(f"file changed during move: {path}")
            if path != source:
                written.append(path)
            (target if path == source else path).write_bytes(revised.encode())
        if source.read_bytes() != original_source:
            raise ValueError(f"plan changed during move: {source}")
        source.unlink()
    except (OSError, ValueError):
        for path in reversed(written):
            path.write_bytes(changes[path][0].encode())
        target.unlink()
        raise
    return target


def git(path, *args):
    result = subprocess.run(["git", "-C", str(path), *args], text=True, capture_output=True)
    if result.returncode:
        raise ValueError(result.stderr.strip() or "cannot inspect Git checkout")
    return result.stdout.rstrip("\n")


def worktrees(root):
    lines = ["# Git worktrees", ""]
    data = git(root, "worktree", "list", "--porcelain", "-z")
    for record in data.rstrip("\0").split("\0\0"):
        fields = dict(item.partition(" ")[::2] for item in record.split("\0"))
        path = Path(fields["worktree"])
        lines.append(f"## {path}")
        lines.append("")
        lines.append("- Branch: " + fields.get("branch", "detached").removeprefix("refs/heads/"))
        lines.append("- HEAD: " + fields.get("HEAD", "unavailable"))
        if not path.is_dir() or "prunable" in fields:
            lines.append("- Checkout unavailable")
        else:
            lines.append("- Git directory: " + git(path, "rev-parse", "--path-format=absolute", "--git-common-dir"))
            if "branch" in fields:
                upstream = git(path, "for-each-ref", "--format=%(upstream:short) %(upstream:track)", fields["branch"])
                lines.append("- Upstream: " + (upstream.strip() or "none"))
                if upstream.strip() and "[gone]" not in upstream:
                    base = subprocess.run(["git", "-C", str(path), "merge-base", "HEAD", "@{upstream}"],
                                          capture_output=True, text=True)
                    lines.append("- Merge base: " + (base.stdout.strip() or "unavailable"))
            sparse = subprocess.run(["git", "-C", str(path), "config", "--bool", "--get", "core.sparseCheckout"],
                                    capture_output=True, text=True)
            if sparse.stdout.strip() == "true":
                lines.append("- Sparse checkout: " + git(path, "sparse-checkout", "list").replace("\n", ", "))
            else:
                lines.append("- Full checkout")
        lines.append("")
    return "\n".join(lines)


def dispatch(args):
    if args.command == "status":
        status(args.root, args.all)
    elif args.command == "plan":
        if args.action == "check":
            check_review(args.source)
            print("Assumptions record format OK. Verify sources and current authority separately.")
        elif args.action == "chat":
            plan.require_owner(args.root, args.owner_thread)
            session = plan.current_owner_thread(args.owner_thread, required=True)
            print(chat_alias(args.root, session))
        elif args.action == "create":
            print(create_plan(args.group, args.description, args.status, args.owner_thread))
        else:
            print(move_plan(args.source, args.status, args.owner_thread, args.dry_run))
    elif args.command == "worktree":
        if args.action == "list":
            print(worktrees(args.root))
        else:
            plan.require_owner(args.root, args.owner_thread)
            local = args.root / "_context" / "local"
            path = local / "git-worktrees.md"
            plan.protect_local(args.root)
            if not local.is_dir() or local.is_symlink() or path.is_symlink() or (args.root / "_context").is_symlink():
                raise ValueError("expected a private local directory in a current plan root")
            if path.exists() and not path.read_text(encoding="utf-8").startswith("<!-- generated by plan.py -->\n"):
                raise ValueError(f"preserving existing file: {path}")
            path.write_text("<!-- generated by plan.py -->\n" + worktrees(args.root), encoding="utf-8")
            print(path)
    else:
        raise ValueError("unknown command")
    return 0
