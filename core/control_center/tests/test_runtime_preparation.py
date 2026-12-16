"""Portable contract tests for ARVILO runtime preparation."""
from __future__ import annotations
import json, tempfile, unittest
from pathlib import Path
from types import SimpleNamespace
from core.control_center.runtime.manager import RuntimeManager
from core.control_center.runtime.preparation import RuntimePreparer, RuntimePreparationError

SOURCE_ROOT = Path(__file__).resolve().parents[3]

class RuntimePreparerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(); self.root = Path(self.temp.name)
        runtime = self.root / "essentials/runtime"
        manifests = runtime / "manifests"; manifests.mkdir(parents=True)
        manifests.joinpath("bootstrap_manifest.json").write_bytes((SOURCE_ROOT / "essentials/runtime/manifests/bootstrap_manifest.json").read_bytes())
        manifests.joinpath("application-requirements.lock").write_bytes((SOURCE_ROOT / "essentials/runtime/manifests/application-requirements.lock").read_bytes())
        marker = self.root / "core/control_center/core/cli/main.py"
        marker.parent.mkdir(parents=True)
        marker.write_text("# temporary ARVILO project marker", encoding="utf-8")
        self.manager = RuntimeManager(self.root)
        self.preparer = RuntimePreparer(self.manager)

    def tearDown(self): self.temp.cleanup()

    def test_manifest_selects_exact_current_platform_artifact(self):
        record = self.preparer.manifest
        self.assertTrue(record["url"].startswith("https://github.com/astral-sh/uv/releases/"))
        self.assertEqual(len(record["sha256"]), 64)
        self.assertEqual(record["archive"], "zip" if self.manager.platform.system == "windows" else "tar.gz")
        self.assertEqual(record["executable"], "uv.exe" if self.manager.platform.system == "windows" else "uv")

    def test_manifest_rejects_unsupported_platform_artifact(self):
        self.manager.platform = SimpleNamespace(system="linux", architecture="riscv64", platform_key="linux-riscv64", scripts_directory="bin", python_executable="python", uv_executable="uv")
        with self.assertRaises(RuntimePreparationError): _ = self.preparer.manifest

    def test_dependency_lock_is_project_local_and_present(self):
        lock = self.preparer.lock_path
        self.assertTrue(lock.is_file())
        self.assertTrue(lock.is_relative_to(self.manager.paths.runtime_root))

    def test_dependency_lock_rejects_path_traversal(self):
        self.manager.manifest["dependency_lock"] = "../../outside.lock"
        with self.assertRaises(RuntimePreparationError): _ = self.preparer.lock_path

    def test_venv_paths_follow_current_platform_conventions(self):
        expected = self.manager.paths.environment_root / ".venv"
        expected = expected / "Scripts/python.exe" if self.manager.platform.system == "windows" else expected / "bin/python"
        self.assertEqual(self.preparer.venv_python, expected)
        self.assertTrue(self.preparer.venv_python.is_relative_to(self.manager.paths.runtime_root))

    def test_missing_venv_is_not_reported_as_valid(self):
        self.assertFalse(self.preparer._validate_venv(self.preparer.venv_python))

if __name__ == "__main__": unittest.main()