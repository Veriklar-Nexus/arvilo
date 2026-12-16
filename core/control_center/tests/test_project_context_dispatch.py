"""Tests for ARVILO project-local entry points and launcher boundaries."""
from __future__ import annotations
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]

class ProjectContextDispatchTests(unittest.TestCase):
    def test_windows_root_entrypoint_searches_from_current_directory(self):
        source = (ROOT / "arvilo.cmd").read_text(encoding="utf-8")
        self.assertIn('set "ARVILO_SEARCH=%CD%"', source)
        self.assertIn(":ARVILO_NO_PROJECT", source)
        self.assertIn("ARVILO could not identify a project", source)
        self.assertIn('core\\launcher\\windows\\arvilo.ps1', source)
        self.assertNotIn("CALLER_ROOT", source)

    def test_posix_root_entrypoint_searches_from_current_directory(self):
        source = (ROOT / "arvilo").read_text(encoding="utf-8")
        self.assertIn("SEARCH_DIR=$(pwd -P)", source)
        self.assertIn("ARVILO could not identify a project", source)
        self.assertIn('LAUNCHER="$PROJECT_ROOT/core/launcher/posix/arvilo"', source)
        self.assertNotIn("CALLER_ROOT", source)

    def test_native_launchers_reject_execution_outside_their_project(self):
        windows = (ROOT / "core/launcher/windows/arvilo.ps1").read_text(encoding="utf-8-sig")
        posix = (ROOT / "core/launcher/posix/arvilo").read_text(encoding="utf-8")
        self.assertIn("Get-Location).ProviderPath", windows)
        self.assertIn("ARVILO can only run from within its own project directory", windows)
        self.assertIn("case \"$PWD/\" in", posix)
        self.assertIn("ARVILO can only run from within its own project directory", posix)

    def test_native_launchers_use_project_local_runtime_and_identity_helpers(self):
        windows = (ROOT / "core/launcher/windows/arvilo.ps1").read_text(encoding="utf-8-sig")
        posix = (ROOT / "core/launcher/posix/arvilo").read_text(encoding="utf-8")
        self.assertIn("$envRoot = Join-Path $root 'essentials\\runtime'", windows)
        self.assertIn("$bootstrap = Join-Path $envRoot 'bootstrap.ps1'", windows)
        self.assertIn("Join-Path $root 'core\\launcher\\identity\\ensure_identity.ps1'", windows)
        self.assertIn('BOOTSTRAP="$ENV_ROOT/bootstrap.sh"', posix)
        self.assertIn('IDENTITY_HELPER="$ROOT/core/launcher/identity/ensure_identity.sh"', posix)
        self.assertNotIn("Get-QVSystemInfo", windows)

    def test_identity_recovery_is_project_local_and_does_not_persist_path_changes(self):
        windows = (ROOT / "core/launcher/identity/ensure_identity.ps1").read_text(encoding="utf-8-sig")
        posix = (ROOT / "core/launcher/identity/ensure_identity.sh").read_text(encoding="utf-8")
        self.assertIn("$ProjectRoot 'core\\control_center\\system\\setup\\setup.ps1'", windows)
        self.assertIn("-IdentityOnly", windows)
        self.assertIn('SETUP_SCRIPT="$PROJECT_ROOT/core/control_center/system/setup/setup.sh"', posix)
        self.assertIn('--identity-only', posix)
        self.assertNotIn("SetEnvironmentVariable", windows)
        self.assertNotIn("EnvironmentVariableTarget", windows)
        self.assertNotIn(".bashrc", posix)
        self.assertNotIn(".profile", posix)

if __name__ == "__main__":
    unittest.main()