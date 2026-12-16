"""Portable tests for ARVILO's project-local runtime manager."""
from __future__ import annotations
import json, tempfile, unittest
from pathlib import Path
from core.control_center.runtime.manager import RuntimeDiscoveryError, RuntimeLockError, RuntimeManager, RuntimeErrorBase, RuntimeOperationLock
from core.control_center.platform.context import PlatformContext

SOURCE_ROOT = Path(__file__).resolve().parents[3]

class RuntimeManagerTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        manifest = self.root / "essentials/runtime/manifests/bootstrap_manifest.json"
        manifest.parent.mkdir(parents=True)
        manifest.write_bytes((SOURCE_ROOT / "essentials/runtime/manifests/bootstrap_manifest.json").read_bytes())
        marker = self.root / "core/control_center/core/cli/main.py"
        marker.parent.mkdir(parents=True)
        marker.write_text("# temporary ARVILO project marker", encoding="utf-8")
        self.manager = RuntimeManager(self.root)

    def tearDown(self): self.temp.cleanup()

    def test_manifest_reads_pinned_versions(self):
        self.assertEqual(self.manager.python_version, "3.14.10")
        self.assertTrue(self.manager.uv_version)

    def test_manifest_rejects_unsupported_schema(self):
        self.manager.paths.manifest_file.write_text('{"schema_version": 9}', encoding="utf-8")
        self.manager._manifest = None
        with self.assertRaises(RuntimeDiscoveryError): _ = self.manager.manifest

    def test_runtime_paths_are_project_local(self):
        for path in (self.manager.paths.runtime_root, self.manager.paths.python_root, self.manager.paths.tools_root, self.manager.paths.environment_root, self.manager.paths.state_root, self.manager.paths.temp_root):
            self.assertTrue(path.is_relative_to(self.root))

    def test_system_python_is_rejected_as_candidate(self):
        self.assertIsNone(self.manager.probe_python(Path("/usr/bin/python3")))

    def test_wsl_context_selects_linux_execution_adapter(self):
        context = PlatformContext("linux", "x86_64", True, "windows", 2)
        manager = RuntimeManager(self.root, platform_context=context)
        self.assertEqual(manager.context.execution_os, "linux")
        self.assertEqual(type(manager.adapter).__name__, "LinuxAdapter")
        self.assertTrue(manager.context.is_wsl)
        self.assertEqual(manager.context.host_os, "windows")

    def test_child_environment_is_project_scoped_without_creating_directories(self):
        env = self.manager.child_environment(create_directories=False)
        self.assertEqual(Path(env["UV_PYTHON_INSTALL_DIR"]), self.manager.paths.python_root)
        self.assertEqual(Path(env["TMPDIR"]), self.manager.paths.temp_root)
        self.assertFalse(self.manager.paths.temp_root.exists())

    def test_runtime_state_write_is_atomic_and_project_scoped(self):
        target = self.manager.paths.temp_root / "runtime-manager-test.json"
        self.manager.write_json_atomic(target, {"status": "ok", "product": "ARVILO"})
        self.assertEqual(json.loads(target.read_text(encoding="utf-8"))["product"], "ARVILO")
        self.assertEqual(list(target.parent.glob(f".{target.name}.*.tmp")), [])

    def test_runtime_state_write_rejects_external_path(self):
        with tempfile.TemporaryDirectory() as outside:
            with self.assertRaises(RuntimeErrorBase): self.manager.write_json_atomic(Path(outside) / "outside.json", {"x": 1})

    def test_runtime_lock_is_exclusive_and_released(self):
        path = self.manager.paths.temp_root / "manager-test.lock"
        first, second = RuntimeOperationLock(path, stale_after=60), RuntimeOperationLock(path, stale_after=60)
        with first:
            with self.assertRaises(RuntimeLockError): second.__enter__()
            self.assertTrue(path.is_file())
        self.assertFalse(path.exists())

    def test_recent_incomplete_lock_is_not_stolen(self):
        path = self.manager.paths.temp_root / "incomplete.lock"
        path.parent.mkdir(parents=True, exist_ok=True); path.write_text("", encoding="utf-8")
        try:
            with self.assertRaises(RuntimeLockError): RuntimeOperationLock(path, stale_after=60).__enter__()
            self.assertTrue(path.exists())
        finally: path.unlink(missing_ok=True)

if __name__ == "__main__": unittest.main()