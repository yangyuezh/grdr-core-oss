from __future__ import annotations

import importlib.util
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest.mock import patch


ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
import configure_core
import grdr_paths


class PublicDefaultsTests(unittest.TestCase):
    def test_default_registry_does_not_touch_existing_upstream_state(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            home = Path(temporary).resolve()
            old = home / ".grdr" / "registry" / "sources.jsonl"
            old.parent.mkdir(parents=True)
            old.write_text("upstream sentinel\n", encoding="utf-8")
            with patch.dict(os.environ, clear=True), patch.object(Path, "home", return_value=home):
                target = grdr_paths.ensure_registry_root()
            self.assertEqual(target, home / ".grdr-oss" / "registry")
            self.assertEqual(old.read_text(encoding="utf-8"), "upstream sentinel\n")
            self.assertEqual((target / "sources.jsonl").read_text(encoding="utf-8"), "")

    def test_default_configuration_preserves_existing_upstream_pointer(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            home = Path(temporary).resolve()
            old = home / ".codex" / "grdr-core-root"
            old.parent.mkdir()
            old.write_text("existing private core\n", encoding="utf-8")
            with (
                patch.dict(os.environ, clear=True),
                patch.object(Path, "home", return_value=home),
                patch.object(sys, "argv", ["configure_core.py"]),
            ):
                self.assertEqual(configure_core.main(), 0)
            self.assertEqual(old.read_text(encoding="utf-8"), "existing private core\n")
            new = old.with_name("grdr-core-oss-root")
            self.assertEqual(Path(new.read_text().strip()), ROOT)

    def test_bundled_launchers_ignore_upstream_pointer(self) -> None:
        with tempfile.TemporaryDirectory() as temporary:
            home = Path(temporary).resolve()
            private = home / "private-core"
            (private / "scripts").mkdir(parents=True)
            (private / "scripts" / "grdr.py").write_text("", encoding="utf-8")
            (private / "VERSION").write_text("0.0.0", encoding="utf-8")
            (private / "skill" / "grdr").mkdir(parents=True)
            (private / "skill" / "grdr" / "SKILL.md").write_text("", encoding="utf-8")
            pointer = home / ".codex" / "grdr-core-root"
            pointer.parent.mkdir()
            pointer.write_text(str(private), encoding="utf-8")
            for index, launcher in enumerate(sorted((ROOT / "skill").glob("*/scripts/grdr.py"))):
                with self.subTest(launcher=launcher.parent.parent.name):
                    spec = importlib.util.spec_from_file_location(f"public_launcher_{index}", launcher)
                    module = importlib.util.module_from_spec(spec)
                    spec.loader.exec_module(module)
                    with (
                        patch.dict(os.environ, clear=True),
                        patch.object(Path, "home", return_value=home),
                        patch.object(Path, "cwd", return_value=home),
                    ):
                        self.assertEqual(module.resolve_core(), ROOT)


if __name__ == "__main__":
    unittest.main()
