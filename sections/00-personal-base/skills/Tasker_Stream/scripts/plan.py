#!/usr/bin/env python3
"""Inspect and create small owner plan homes."""

import argparse
import os
import re
import sys
import tempfile
from datetime import date
from pathlib import Path
from urllib.parse import quote
from uuid import UUID

ACTIVE_STATUSES = ("active", "backlog", "completed")
ALL_STATUSES = (*ACTIVE_STATUSES, "archived")
# Count existing undated groups and new dated groups in the same sequence.
GROUP_SUFFIX = r"(?:-| [0-9]{4}-[0-9]{2}-[0-9]{2} ).+$"
GROUP_PATTERN = re.compile(r"^([A-Za-z][A-Za-z0-9_]*)-(\d+)" + GROUP_SUFFIX)
EXTERNAL_GROUP_PATTERN = re.compile(r"^ext-[A-Za-z][A-Za-z0-9]*-\d+" + GROUP_SUFFIX)
PLAN_PATTERN = re.compile(r"^plan-(\d+)\s+.+\.md$")
GROUP_TYPE_PATTERN = re.compile(r"^[A-Za-z][A-Za-z0-9_]*$")
SLUG_PATTERN = re.compile(r"^[A-Za-z0-9][A-Za-z0-9_-]*$")
OWNER_THREAD_PREFIX = "codex://threads/"
LOCAL_REGISTER = Path("_context/local/sessions.md")
PROJECT_MEMORY = Path("_context/MEMORY.md")
TEMPLATES = Path(__file__).resolve().parents[1] / "templates"
STATUS_PATTERNS = (
    re.compile(r"^\s*(?:-\s*)?status:\s*([A-Za-z_-]+)\b", re.IGNORECASE),
    re.compile(r"^\s*(?:-\s*)?\*\*status:\*\*\s*([A-Za-z_-]+)\b", re.IGNORECASE),
)
STATUS_NAMES = {
    "active": "active",
    "blocked": "active",
    "in-progress": "active",
    "in_progress": "active",
    "backlog": "backlog",
    "planned": "backlog",
    "queued": "backlog",
    "complete": "completed",
    "completed": "completed",
    "done": "completed",
    "abandoned": "archived",
    "archived": "archived",
}


def existing_directory(path: Path) -> None:
    if path.is_symlink() or (path.exists() and not path.is_dir()):
        raise ValueError(f"expected a directory: {path}")


def validate_group_type(group_type: str) -> str:
    if not GROUP_TYPE_PATTERN.fullmatch(group_type):
        raise ValueError(
            "group type must start with a letter and contain only letters, numbers, or underscores"
        )
    return group_type


def validate_slug(slug: str) -> str:
    if not SLUG_PATTERN.fullmatch(slug):
        raise ValueError("group slug must contain only letters, numbers, hyphens, or underscores")
    return slug


def validate_description(description: str) -> str:
    description = description.strip()
    if description.endswith(".md"):
        description = description[:-3].rstrip()
    if not description or "/" in description or "\\" in description or "\n" in description:
        raise ValueError("plan description must be a nonempty filename without path separators")
    return description


def positive_digits(value: str) -> int:
    try:
        digits = int(value)
    except ValueError as error:
        raise argparse.ArgumentTypeError("digits must be a positive integer") from error
    if digits <= 0:
        raise argparse.ArgumentTypeError("digits must be a positive integer")
    return digits


def next_group_name(plan_root: Path, group_type: str, slug: str, digits: int | None = None) -> str:
    existing_directory(plan_root)
    validate_group_type(group_type)
    validate_slug(slug)
    highest_number = 0
    number_width = 0
    if plan_root.exists():
        for entry in plan_root.iterdir():
            if not entry.is_dir():
                continue
            if EXTERNAL_GROUP_PATTERN.fullmatch(entry.name):
                continue
            match = GROUP_PATTERN.fullmatch(entry.name)
            if match:
                highest_number = max(highest_number, int(match.group(2)))
                number_width = max(number_width, len(match.group(2)))
    width = digits if digits is not None else number_width or 3
    return f"{group_type}-{highest_number + 1:0{width}d} {date.today().isoformat()} {slug}"


def next_plan_path(group_root: Path, description: str, status: str) -> Path:
    existing_directory(group_root)
    description = validate_description(description)
    highest_number = 0
    if group_root.exists():
        for status_name in ALL_STATUSES:
            status_directory = group_root / status_name
            if not status_directory.is_dir():
                continue
            for entry in status_directory.iterdir():
                if not entry.is_file():
                    continue
                match = PLAN_PATTERN.fullmatch(entry.name)
                if match:
                    highest_number = max(highest_number, int(match.group(1)))
    return group_root / status / f"plan-{highest_number + 1:02d} {description}.md"


def write_if_missing(path: Path, contents: str) -> None:
    if path.exists() or path.is_symlink():
        if path.is_symlink() or not path.is_file():
            raise ValueError(f"expected a regular file: {path}")
        return
    with path.open("x", encoding="utf-8") as stream:
        stream.write(contents)


def normalize_owner_thread(value: str) -> str:
    # Other runtimes supply their own verified, opaque session identifier.
    if not value.startswith("codex:") and re.fullmatch(
        r"[a-z][a-z0-9+.-]*://(?:sessions|threads)/[A-Za-z0-9][A-Za-z0-9._~-]*", value
    ):
        return value
    thread_id = value.removeprefix(OWNER_THREAD_PREFIX)
    try:
        identifier = UUID(thread_id)
    except (AttributeError, ValueError) as error:
        raise ValueError(
            f"invalid owner thread: {value!r}; expected a UUID or runtime session URI"
        ) from error
    return f"{OWNER_THREAD_PREFIX}{identifier}"


def current_owner_thread(owner_thread: str | None, *, required: bool = False) -> str | None:
    configured = normalize_owner_thread(owner_thread) if owner_thread else None
    current_value = os.environ.get("CODEX_THREAD_ID")
    current = normalize_owner_thread(current_value) if current_value else None

    if configured and current and configured != current:
        raise ValueError(
            f"owner thread mismatch: --owner-thread is {configured} but CODEX_THREAD_ID is {current}"
        )
    if required and not (configured or current):
        raise ValueError("owner thread unavailable; set CODEX_THREAD_ID or pass --owner-thread")
    return configured or current


def register_path(root: Path) -> Path:
    """Select exactly one layout without inferring membership from shared prose."""
    for path in (root, root / "_context", root / "_context/local"):
        existing_directory(path)
    local = root / LOCAL_REGISTER
    legacy = root / "OWNERS.md"
    memory = root / PROJECT_MEMORY
    for path in (legacy, local, memory, root / "MEMORY.md"):
        if path.is_symlink() or (path.exists() and not path.is_file()):
            raise ValueError(f"expected a regular file: {path}")
    if (memory.exists() or local.exists()) and (legacy.exists() or (root / "MEMORY.md").exists()):
        raise ValueError("ambiguous owner layout: resolve legacy and current records before continuing")
    return local if memory.exists() or local.exists() else legacy


def parse_register(path: Path, lines: list[str]) -> dict[str, tuple[int, str, str]]:
    """Map identities to source lines, status and authorization without losing prose."""
    sections = [index for index, line in enumerate(lines) if line.strip() == "## Owners"]
    if len(sections) != 1:
        raise ValueError(f"invalid owner register: expected one ## Owners section: {path}")
    rows = []
    for index in range(sections[0] + 1, len(lines)):
        line = lines[index]
        if re.match(r"^#{1,6}\s", line):
            break
        if line.strip():
            rows.append(index)

    def cells(index: int) -> list[str]:
        row = lines[index].strip()
        if not row.startswith("|") or not row.endswith("|"):
            raise ValueError(f"invalid owner register table row: {path}: {row!r}")
        values = [value.strip() for value in row[1:-1].split("|")]
        if len(values) != 3:
            raise ValueError(f"invalid owner register table row: {path}: {row!r}")
        return values

    if len(rows) < 2 or cells(rows[0]) != ["Thread", "Status", "Authorization"]:
        raise ValueError(f"invalid owner register table header: {path}")
    if not all(re.fullmatch(r":?-{3,}:?", value) for value in cells(rows[1])):
        raise ValueError(f"invalid owner register table separator: {path}")
    entries = {}
    for row in rows[2:]:
        thread, status, authorization = cells(row)
        if normalize_owner_thread(thread) != thread:
            raise ValueError(f"invalid owner register thread: {path}: {thread!r}")
        if thread in entries:
            raise ValueError(f"duplicate owner register thread: {path}: {thread}")
        if status not in ("active", "revoked"):
            raise ValueError(f"invalid owner register status: {path}: {status!r}")
        if not authorization:
            raise ValueError(f"missing owner register authorization: {path}: {thread}")
        entries[thread] = (row, status, authorization)
    if not any(status == "active" for _, status, _ in entries.values()):
        raise ValueError(f"owner register has no active owners: {path.name}")
    return entries


def read_register(path: Path, current: str | None = None) -> list[str]:
    if not path.exists():
        raise ValueError(f"missing owner register: {path}")
    lines = path.read_text(encoding="utf-8").splitlines(keepends=True)
    entries = parse_register(path, lines)
    if current and (current not in entries or entries[current][1] != "active"):
        raise ValueError(f"owner thread mismatch: current thread {current} is not active in {path.name}")
    return lines


def require_owner(plan_root: Path, owner_thread: str | None) -> None:
    path = register_path(plan_root)
    read_register(path, current_owner_thread(owner_thread, required=True))
    if path.name == "sessions.md" and not (plan_root / PROJECT_MEMORY).is_file():
        raise ValueError(f"missing project MEMORY.md: {plan_root / PROJECT_MEMORY}")


def validate_authorization(text: str) -> str:
    if not text.strip() or "|" in text or text.splitlines() != [text]:
        raise ValueError("authorization must be a single nonempty table cell")
    return text.strip()


def owner_register(owner_thread: str, authorization: str) -> str:
    return (
        "# Owner threads\n\n"
        "## Owners\n\n"
        "| Thread | Status | Authorization |\n"
        "| --- | --- | --- |\n"
        f"| {owner_thread} | active | {authorization} |\n"
    )


def create_register(root: Path, current: str, reason: str) -> None:
    path = root / LOCAL_REGISTER
    path.parent.mkdir(mode=0o700, parents=True, exist_ok=True)
    with path.open("x", encoding="utf-8") as stream:
        stream.write(owner_register(current, reason))


def initialize(root: Path, owner_thread: str | None, authorization: str) -> None:
    existing_directory(root)
    current = current_owner_thread(owner_thread, required=True)
    reason = validate_authorization(authorization)
    if root.exists() and any(root.iterdir()):
        raise ValueError(f"init requires an empty plan root: {root}")
    files = {
        "README.md": (TEMPLATES / "project-readme.md").read_text(encoding="utf-8"),
        "AGENTS.md": (TEMPLATES / "project-agents.md").read_text(encoding="utf-8"),
        PROJECT_MEMORY: (TEMPLATES / "memory.md").read_text(encoding="utf-8"),
        ".gitignore": "/_context/local/\n",
    }
    root.mkdir(parents=True, exist_ok=True)
    (root / "_context").mkdir()
    for name, text in files.items():
        with (root / name).open("x", encoding="utf-8") as stream:
            stream.write(text)
    create_register(root, current, reason)


def private_directory_ignored(root: Path) -> bool:
    path = root / ".gitignore"
    if path.is_symlink() or not path.is_file():
        return False
    return any(line in ("/_context/local/", "_context/local/") for line in path.read_text(encoding="utf-8").splitlines())


def manage_owner(args: argparse.Namespace) -> None:
    root = args.plan_root
    path = register_path(root)
    if args.action == "show":
        print("".join(read_register(path)), end="")
        return
    if path != root / LOCAL_REGISTER or not (root / PROJECT_MEMORY).is_file():
        raise ValueError("migrate the legacy root before editing session membership")
    current = current_owner_thread(args.owner_thread, required=True)
    target = normalize_owner_thread(args.session) if args.session else current
    reason = validate_authorization(args.authorization)
    if args.action == "register" and args.bootstrap:
        if path.exists() or current != target or path.parent.exists():
            raise ValueError("bootstrap is only for the assigned current session in a fresh clone")
        for file in (root / "README.md", root / "AGENTS.md", root / ".gitignore"):
            if file.is_symlink() or not file.is_file():
                raise ValueError(f"expected a regular file: {file}")
        if not private_directory_ignored(root):
            raise ValueError("ignore /_context/local/ before registering sessions")
        create_register(root, current, reason)
        return

    lines = read_register(path, current)
    original = "".join(lines)
    entries = parse_register(path, lines)
    status = "active" if args.action == "register" else "revoked"
    if target in entries:
        index, previous, basis = entries[target]
        if status == previous:
            raise ValueError(f"{target} is already {status}")
        lines[index] = f"| {target} | {status} | {basis} → {status}: {reason} |\n"
    elif status == "active":
        index = max(row for row, _, _ in entries.values())
        lines[index] = lines[index].rstrip("\n") + "\n"
        lines.insert(index + 1, f"| {target} | active | {reason} |\n")
    else:
        raise ValueError(f"unknown session: {target}")
    parse_register(path, lines)  # Never revoke the final active assignment.
    with tempfile.NamedTemporaryFile("w", dir=path.parent, encoding="utf-8", delete=False) as tmp:
        tmp.writelines(lines)
    try:
        if path != register_path(root) or path.read_text(encoding="utf-8") != original:
            raise ValueError("the session register changed during this operation")
        os.replace(tmp.name, path)
    finally:
        Path(tmp.name).unlink(missing_ok=True)


def plan_contents(description: str, status: str) -> str:
    return f"# {description}\n\n## Goal\n\n{description}\n\n## Work\n\n- [ ] Verify the requested outcome.\n"


def create_group(
    plan_root: Path,
    group_type: str,
    slug: str,
    description: str,
    status: str,
    digits: int | None = None,
    owner_thread: str | None = None,
) -> Path:
    existing_directory(plan_root)
    description = validate_description(description)
    group_name = next_group_name(plan_root, group_type, slug, digits)
    new = not plan_root.exists() or not any(plan_root.iterdir())
    if new:
        initialize(plan_root, owner_thread, "Verified calling thread created this new owner root.")
    require_owner(plan_root, owner_thread)
    readme_path = plan_root / "README.md"
    write_if_missing(readme_path, f"# {plan_root.name}\n")
    group_root = plan_root / group_name
    group_root.mkdir()
    (group_root / status).mkdir()
    plan_path = next_plan_path(group_root, description, status)
    plan_link = quote(plan_path.relative_to(group_root).as_posix())
    write_if_missing(plan_path, plan_contents(description, status))
    write_if_missing(group_root / "README.md", f"# {group_name}\n\n{description}\n\n[Project plans](../README.md) · [Current work](STATE.md)\n")
    write_if_missing(group_root / "STATE.md", f"# Current work\n\n- [Plan 01]({plan_link}) — {description}\n")
    template = (TEMPLATES / "project-readme.md").read_text(encoding="utf-8")
    if new or readme_path.read_text(encoding="utf-8") == template:
        with readme_path.open("a", encoding="utf-8") as stream:
            stream.write(f"\n- [{group_name}]({quote(group_name)}/README.md)\n")
    return plan_path


def recorded_status(path: Path) -> str | None:
    for line in path.read_text(encoding="utf-8").splitlines():
        for pattern in STATUS_PATTERNS:
            match = pattern.match(line)
            if match:
                return STATUS_NAMES.get(match.group(1).lower())
    return None


def looks_like_group(path: Path) -> bool:
    if GROUP_PATTERN.fullmatch(path.name) or EXTERNAL_GROUP_PATTERN.fullmatch(path.name):
        return True
    if (path / "EXEC_STATE.md").exists() or (path / "STATE.md").exists():
        return True
    return any((path / status).exists() for status in ALL_STATUSES)


def check_group(group_root: Path, errors: list[str], modern: bool) -> int:
    if modern and (group_root / "EXEC_STATE.md").exists():
        errors.append(f"resolve competing execution records: {group_root}")
    if modern and not (group_root / "README.md").is_file():
        errors.append(f"missing group README.md: {group_root}")
    if not (group_root / "STATE.md").is_file() and (modern or not (group_root / "EXEC_STATE.md").is_file()):
        errors.append(f"missing execution state: {group_root / 'STATE.md'}")

    for plan in group_root.glob("plan-*.md"):
        errors.append(f"plan must be inside its status directory: {plan}")

    seen_numbers: dict[int, Path] = {}
    plan_count = 0
    for status in ALL_STATUSES:
        status_directory = group_root / status
        if not status_directory.is_dir():
            continue
        for plan in sorted(status_directory.glob("plan-*.md")):
            match = PLAN_PATTERN.fullmatch(plan.name)
            if not match:
                errors.append(f"invalid plan filename: {plan}")
                continue

            plan_count += 1
            number = int(match.group(1))
            if number in seen_numbers:
                errors.append(
                    f"duplicate plan number {number:02d}: {seen_numbers[number]} and {plan}"
                )
            else:
                seen_numbers[number] = plan

            actual_status = recorded_status(plan)
            if actual_status and actual_status != status:
                errors.append(
                    f"status mismatch: {plan} says {actual_status} but is under {status}/"
                )

    if plan_count == 0:
        errors.append(f"missing numbered plan: {group_root}")

    return plan_count


def doctor(plan_root: Path, owner_thread: str | None = None, check_owner: bool = False) -> int:
    errors: list[str] = []
    warnings: list[str] = []
    group_count = 0
    plan_count = 0

    if not plan_root.is_dir():
        print(f"ERROR: missing plan root: {plan_root}")
        return 1

    readme_path = plan_root / "README.md"
    if not readme_path.is_file():
        if (plan_root / "_index_.md").is_file():
            warnings.append(
                f"legacy _index_.md found; add README.md when the owner layout is updated: {plan_root}"
            )
        else:
            errors.append(f"missing root README.md: {readme_path}")
    elif any(
        re.match(r"^\s*owner_thread\s*:", line)
        for line in readme_path.read_text(encoding="utf-8", errors="replace").splitlines()
    ):
        warnings.append(
            f"legacy owner_thread in README.md; verify the assignment before migrating and remove it from README.md: {readme_path}"
        )

    modern = (plan_root / PROJECT_MEMORY).is_file() or (plan_root / LOCAL_REGISTER).exists()
    try:
        path = register_path(plan_root)
        if check_owner or owner_thread is not None:
            require_owner(plan_root, owner_thread)
        elif path.exists():
            read_register(path)
    except (OSError, ValueError) as error:
        errors.append(str(error))

    if modern and not private_directory_ignored(plan_root):
        errors.append(f"missing ignore rule for /_context/local/ in {plan_root / '.gitignore'}")
    if modern and not (plan_root / "AGENTS.md").is_file():
        errors.append(f"missing project AGENTS.md: {plan_root}")
    memory_path = plan_root / (PROJECT_MEMORY if modern else "MEMORY.md")
    if readme_path.is_file() and not memory_path.is_file():
        errors.append(f"missing project MEMORY.md: {memory_path}")

    for entry in sorted(plan_root.iterdir()):
        if not entry.is_dir() or entry.name.startswith(("_", ".")):
            continue
        if not looks_like_group(entry):
            continue
        group_count += 1
        plan_count += check_group(entry, errors, modern)

    for warning in warnings:
        print(f"WARNING: {warning}")
    for error in errors:
        print(f"ERROR: {error}")
    print(
        f"Checked {group_count} groups and {plan_count} plans: {len(errors)} errors, {len(warnings)} warnings."
    )
    return 1 if errors else 0


def argument_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Inspect and create owner plan homes.")
    commands = parser.add_subparsers(dest="command", required=True)

    doctor_command = commands.add_parser("doctor", help="check a plan home without changing it")
    doctor_command.add_argument("plan_root", type=Path)
    doctor_command.add_argument("--check-owner", action="store_true")
    doctor_command.add_argument("--owner-thread", help="also check session authorization")

    init = commands.add_parser("init", help="initialize a new, empty project plan root")
    init.add_argument("plan_root", type=Path)
    init.add_argument("--owner-thread")
    init.add_argument("--authorization", default="Verified calling thread created this new owner root.")

    owner = commands.add_parser("owner", help="inspect or maintain local assignments")
    actions = owner.add_subparsers(dest="action", required=True)
    for action in ("show", "register", "revoke"):
        command = actions.add_parser(action)
        command.add_argument("plan_root", type=Path)
        if action == "show":
            continue
        if action == "register":
            command.add_argument("session", nargs="?", help="defaults to the verified current session")
            command.add_argument("--bootstrap", action="store_true", help="register an assigned owner in a fresh clone")
        else:
            command.add_argument("session")
        command.add_argument("--owner-thread", help="current runtime session")
        command.add_argument("--authorization", required=True, help="basis for this assignment change")

    next_group_command = commands.add_parser(
        "next-group", help="print the next theme or explicitly chosen group name"
    )
    next_group_command.add_argument("plan_root", type=Path)
    next_group_command.add_argument(
        "type_or_slug",
        metavar="type-or-slug",
        help="the group type, or the slug when the type defaults to theme",
    )
    next_group_command.add_argument(
        "slug", nargs="?", help="the group slug when a type is provided"
    )
    next_group_command.add_argument(
        "--digits",
        type=positive_digits,
        help="set the group number width; new themes default to three digits",
    )

    next_plan_command = commands.add_parser("next-plan", help="print the next numbered plan path")
    next_plan_command.add_argument("group_root", type=Path)
    next_plan_command.add_argument("description")
    next_plan_command.add_argument("--status", choices=ALL_STATUSES, default="active")

    group = commands.add_parser("group")
    actions = group.add_subparsers(dest="action", required=True)
    for command in (actions.add_parser("create"), commands.add_parser("create-group")):
        add_group_options(command)

    import operations
    operations.add_commands(commands)
    return parser


def add_group_options(create_group_command: argparse.ArgumentParser) -> None:
    create_group_command.add_argument("plan_root", type=Path)
    create_group_command.add_argument(
        "type_or_slug",
        metavar="type-or-slug",
        help="the group type, or the slug when the type defaults to theme",
    )
    create_group_command.add_argument(
        "slug_or_description",
        metavar="slug-or-description",
        help="the group slug, or the description when the type defaults to theme",
    )
    create_group_command.add_argument(
        "description", nargs="?", help="the plan description when a type is provided"
    )
    create_group_command.add_argument("--status", choices=("active", "backlog"), default="active")
    create_group_command.add_argument(
        "--digits",
        type=positive_digits,
        help="set the group number width; new themes default to three digits",
    )
    create_group_command.add_argument(
        "--owner-thread", help="current runtime session URI or Codex UUID"
    )


def main(argv: list[str] | None = None) -> int:
    parser = argument_parser()
    arguments = parser.parse_args(argv)

    try:
        if arguments.command == "doctor":
            return doctor(arguments.plan_root, arguments.owner_thread, arguments.check_owner)
        if arguments.command == "init":
            initialize(arguments.plan_root, arguments.owner_thread, arguments.authorization)
            print(arguments.plan_root)
            return 0
        if arguments.command == "owner":
            manage_owner(arguments)
            return 0
        if arguments.command == "next-group":
            if arguments.slug is None:
                group_type = "theme"
                slug = arguments.type_or_slug
            else:
                group_type = arguments.type_or_slug
                slug = arguments.slug
            print(next_group_name(arguments.plan_root, group_type, slug, arguments.digits))
            return 0
        if arguments.command == "next-plan":
            print(next_plan_path(arguments.group_root, arguments.description, arguments.status))
            return 0
        if arguments.command in ("create-group", "group"):
            if arguments.description is None:
                group_type = "theme"
                slug = arguments.type_or_slug
                description = arguments.slug_or_description
            else:
                group_type = arguments.type_or_slug
                slug = arguments.slug_or_description
                description = arguments.description
            print(
                create_group(
                    arguments.plan_root,
                    group_type,
                    slug,
                    description,
                    arguments.status,
                    arguments.digits,
                    arguments.owner_thread,
                )
            )
            return 0
        import operations
        return operations.dispatch(arguments)
    except (OSError, ValueError) as error:
        print(f"error: {error}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    sys.dont_write_bytecode = True
    raise SystemExit(main())
