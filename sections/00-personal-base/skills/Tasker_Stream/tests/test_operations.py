"""Exercise user-facing commands against disposable project checkouts."""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path
from urllib.parse import quote

SCRIPT = Path(__file__).resolve().parents[1] / "scripts" / "plan.py"


class OperationTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.repo = Path(temp.name)
        self.root = self.repo / "docs/plans"
        self.session = "11111111-1111-4111-8111-111111111111"
        subprocess.run(["git", "init", "-q", "-b", "main"], cwd=self.repo, check=True)
        self.cli("init", self.root)
        self.first = Path(self.cli("group", "create", self.root, "shells", "Set up shells"))
        self.theme = self.first.parents[1]

    def cli(self, *args, fail=False):
        result = subprocess.run(
            [sys.executable, "-B", SCRIPT, *args],
            env=dict(os.environ, CODEX_THREAD_ID=self.session),
            capture_output=True, text=True, cwd=self.repo,
        )
        self.assertEqual(result.returncode, int(fail), result.stdout + result.stderr)
        return result.stdout.strip()

    def test_index_and_state(self):
        original = (self.root / "README.md").read_text()
        other = Path(self.cli("group", "create", self.root, "packages", "Package software"))
        index = (self.root / "README.md").read_text()
        self.assertEqual(index, original)
        self.assertIn(quote(self.theme.name) + "/README.md", index)
        for theme in (self.theme, other.parents[1]):
            self.assertTrue((theme / "STATE.md").is_file())
        self.assertIn("Set up shells", (self.theme / "README.md").read_text())
        self.cli("doctor", self.root, "--check-owner")
        (self.theme / "EXEC_STATE.md").write_text("Conflicting record")
        self.cli("doctor", self.root, fail=True)

    def test_plan_move_and_preview(self):
        new = Path(self.cli("plan", "create", self.theme, "Check paths", "--status", "backlog"))
        self.assertEqual(new.name, "plan-02 Check paths.md")
        self.assertIn("Set up shells", self.cli("status", self.root))
        self.assertNotIn("Check paths", self.cli("status", self.root))
        self.assertIn("Check paths", self.cli("status", self.root, "--all"))
        dest = self.theme / "active" / new.name
        new.write_text("Status: backlog\nNext: Check the paths\n")
        old = quote(str(new.relative_to(self.root)))
        updated = quote(str(dest.relative_to(self.root)))
        index = self.root / "README.md"
        index.write_text(f'[plan]({old}#test "Title")\n[ref]: {old}\n~~~\n[example]({old})\n~~~\n')
        self.assertIn(str(index), self.cli("plan", "move", new, "active", "--dry-run"))
        self.assertTrue(new.exists())
        self.assertFalse(dest.exists())
        self.assertEqual(self.cli("plan", "move", new, "active"), str(dest))
        self.assertEqual(index.read_text(), f'[plan]({updated}#test "Title")\n[ref]: {updated}\n~~~\n[example]({old})\n~~~\n')
        self.assertTrue(dest.read_text().startswith("Status: active"))
        self.assertIn("Next: Check the paths", self.cli("status", self.root))
        self.cli("doctor", self.root)

    def test_move_refuses_existing_target_and_unauthorized_changes(self):
        dest = self.theme / "completed" / self.first.name
        dest.parent.mkdir()
        dest.write_text("Do not replace")
        self.cli("plan", "move", self.first, "completed", fail=True)
        self.assertEqual(dest.read_text(), "Do not replace")
        self.session = "22222222-2222-4222-8222-222222222222"
        self.cli("plan", "move", self.first, "archived", fail=True)
        self.cli("plan", "create", self.theme, "Other", fail=True)
        self.assertTrue(self.first.exists())
        self.assertFalse((self.theme / "archived").exists())

    def test_local_snapshot_preserves_recovery_notes(self):
        def git(*args):
            return subprocess.check_output(["git", *args], cwd=self.repo, text=True).strip()

        git("-c", "user.name=Example", "-c", "user.email=test@example.org",
            "-c", "commit.gpgsign=false", "commit", "-q", "--allow-empty", "-m", "Initial")
        git("worktree", "add", "-q", "--detach", "second tree")
        local = self.root / "_context/local"
        notes = local / "worktrees.md"
        notes.write_text("Keep me")
        self.assertIn("second tree", self.cli("worktree", "list", self.root))
        snapshot = Path(self.cli("worktree", "refresh", self.root))
        self.assertEqual(notes.read_text(), "Keep me")
        self.assertIn(git("rev-parse", "HEAD"), snapshot.read_text())
        git("check-ignore", str(snapshot))
        snapshot.write_text("Manual changes")
        self.cli("worktree", "refresh", self.root, fail=True)
        self.assertEqual(snapshot.read_text(), "Manual changes")
