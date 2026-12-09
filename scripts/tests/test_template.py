"""template.py: a project started from a clone, then updated from the template."""

from __future__ import annotations

import sys
import unittest

from support import TreeCase, run


class Template(TreeCase):
    def test_a_project_starts_from_a_clone_and_takes_later_changes(self):
        project = self.base / "product"
        run("git", "clone", "-q", self.root, project, cwd=self.base)
        tool = [sys.executable, "scripts/template.py"]
        started = run(*tool, "init", "Product One", cwd=project)
        self.assertIn("Product One starts from the template", started.stdout)
        self.assertEqual(run("git", "remote", cwd=project).stdout.strip(), "template")
        settings = (project / "process.toml").read_text()
        self.assertIn('name = "Product One"', settings)
        self.assertIn(f'source = "{self.root}"', settings)
        self.assertEqual(run(sys.executable, "check.py", cwd=project).returncode, 0)
        self.assertIn("already the project Product One", run(*tool, "init", "Again", cwd=project, check=False).stderr)

        # The project tunes one file, the template changes another and the same one elsewhere.
        (project / "handoff.md").write_text("# Orientation\n\nThe product's own.\n")
        self.commit(project, "the product's orientation")
        (self.root / "docs/new-guide.md").write_text("# A new guide\n")
        self.commit(self.root, "the template gains a guide")
        updated = run(*tool, "update", cwd=project)
        self.assertIn("the template gains a guide", updated.stdout)
        self.assertTrue((project / "docs/new-guide.md").exists())
        self.assertIn("The product's own.", (project / "handoff.md").read_text())
        self.assertIn("nothing new on template/main", run(*tool, "update", cwd=project).stdout)

        # A change on both sides of one passage is a conflict the project resolves.
        (project / "SPEC.md").write_text("# Specification\n\nThe product's.\n")
        self.commit(project, "the product's specification")
        (self.root / "SPEC.md").write_text("# Specification\n\nThe template's.\n")
        self.commit(self.root, "the template's specification")
        conflict = run(*tool, "update", cwd=project, check=False)
        self.assertEqual(conflict.returncode, 1)
        self.assertIn("conflict with the project's in:\nSPEC.md", conflict.stderr)


if __name__ == "__main__":
    unittest.main()
