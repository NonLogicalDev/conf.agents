"""Check plan privacy in disposable repositories using their real clients."""

import os
import shutil
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

SCRIPT = Path(__file__).resolve().parents[1] / "scripts/plan.py"


class PrivacyTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.repo = Path(temp.name)
        self.root = self.repo / "docs/plans [one]"
        self.local = self.root / "_context/local"
        self.env = dict(os.environ, CODEX_THREAD_ID="11111111-1111-4111-8111-111111111111",
                        HGRCPATH=os.devnull, GIT_CONFIG_GLOBAL=os.devnull)

    def cmd(self, *args, fail=False):
        result = subprocess.run(args, env=self.env, cwd=self.repo, text=True, capture_output=True)
        self.assertEqual(result.returncode, int(fail), result.stderr + result.stdout)
        return result.stdout

    def plan(self, action, *args, fail=False):
        return self.cmd(sys.executable, "-B", SCRIPT, *action.split(), self.root, *args, fail=fail)

    def test_existing_parent_rule_and_fresh_checkout(self):
        self.cmd("git", "init", "-q")
        (self.repo / ".gitignore").write_text("**/_context/local/\n")
        self.plan("init")
        self.assertFalse((self.root / ".gitignore").exists())
        self.cmd("git", "check-ignore", self.local / "sessions.md")
        shutil.rmtree(self.local)
        self.plan("doctor")
        self.plan("owner register", "--bootstrap", "--authorization", "Assigned")
        self.plan("doctor", "--check-owner")

    def test_git_checks_effective_rules_and_tracked_files(self):
        self.cmd("git", "init", "-q")
        self.plan("init")
        ignore = self.root / ".gitignore"
        self.assertEqual(ignore.read_text(), "/_context/local/\n")
        ignore.write_text("/_context/local/\n!/_context/local/\n")
        self.plan("doctor", fail=True)
        self.plan("owner register", "opencode://sessions/other", "--authorization", "Assigned", fail=True)
        ignore.write_text("/_context/local/\n")
        self.cmd("git", "add", "-f", "--", self.local / "sessions.md")
        self.assertIn("tracks files", self.plan("doctor", fail=True))
        self.plan("owner register", "opencode://sessions/other", "--authorization", "Assigned", fail=True)
        self.assertNotIn("other", (self.local / "sessions.md").read_text())

    def test_new_repository_on_existing_root(self):
        self.plan("init")
        self.assertFalse((self.root / ".gitignore").exists())
        self.cmd("git", "init", "-q")
        self.plan("doctor", fail=True)
        self.assertFalse((self.root / ".gitignore").exists())
        (self.root / ".gitignore").write_text("/_context/local/\n")
        self.plan("doctor")

    def test_plan_root_is_repository(self):
        self.root = self.repo
        self.cmd("git", "init", "-q")
        ignore = self.repo / ".gitignore"
        ignore.write_text("existing")
        self.plan("init")
        self.assertEqual(ignore.read_text(), "existing\n/_context/local/\n")
        self.plan("doctor")

    def test_other_vcs_does_not_get_git_files_or_private_data(self):
        (self.repo / ".svn").mkdir()
        self.plan("init", fail=True)
        self.assertFalse(self.local.exists())
        self.assertFalse((self.root / ".gitignore").exists())

    @unittest.skipUnless(shutil.which("hg"), "Mercurial unavailable")
    def test_mercurial(self):
        self.cmd("hg", "init")
        ignore = self.repo / ".hgignore"
        ignore.write_text("syntax: glob\n*.tmp")
        self.plan("init")
        self.assertTrue(ignore.read_text().startswith("syntax: glob\n*.tmp\nregexp:^"))
        self.assertFalse((self.root / ".gitignore").exists())
        self.assertIn("sessions.md", self.cmd("hg", "status", "-i"))
        self.assertIn("MEMORY.md", self.cmd("hg", "status", "-u"))
        self.plan("doctor")
        self.cmd("hg", "add", self.local / "sessions.md")
        self.plan("doctor", fail=True)

    @unittest.skipUnless(shutil.which("jj"), "Jujutsu unavailable")
    def test_jujutsu(self):
        for option in ("--no-colocate", "--colocate"):
            with self.subTest(option=option):
                repo = self.repo / option[2:]
                self.cmd("jj", "git", "init", option, repo)
                self.root = repo / "docs/plans"
                self.plan("init")
                self.plan("doctor")
                files = self.cmd("jj", "-R", repo, "file", "list")
                self.assertIn("MEMORY.md", files)
                self.assertNotIn("sessions.md", files)
                (self.root / ".gitignore").unlink()
                self.plan("doctor", fail=True)
                self.assertNotIn("sessions.md", self.cmd("jj", "-R", repo, "--ignore-working-copy", "file", "list"))

    @unittest.skipUnless(shutil.which("sl"), "Sapling unavailable")
    def test_sapling(self):
        self.env.update(CHGDISABLE="1", SL_CONFIG_PATH=os.devnull)
        self.cmd("sl", "init")
        self.plan("init")
        self.assertIn("sessions.md", self.cmd("sl", "status", "-i"))
        self.assertIn("MEMORY.md", self.cmd("sl", "status", "-u"))
        self.plan("doctor")
        (self.root / ".gitignore").unlink()
        self.cmd("sl", "add", self.local / "sessions.md")
        (self.root / ".gitignore").write_text("/_context/local/\n")
        self.assertIn("tracks files", self.plan("doctor", fail=True))
