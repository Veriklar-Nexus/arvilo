"""Offline tests for ARVILO's current Main-only Update CLI."""
from __future__ import annotations

import io
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import Mock, patch

from core.control_center.core.cli import main as cli


class UpdateCLITests(unittest.TestCase):
    def test_bare_update_routes_to_main_checker(self):
        with patch.object(cli, "_check_main_updates", return_value=0) as check:
            result = cli.handle_update([])
        self.assertEqual(result, 0)
        check.assert_called_once_with()

    def test_legacy_update_flags_are_rejected(self):
        for args in (["--release"], ["--main"], ["--check"], ["--check", "main"]):
            with self.subTest(args=args):
                output = io.StringIO()
                with redirect_stdout(output):
                    result = cli.handle_update(list(args))
                self.assertEqual(result, 2)
                self.assertIn("Usage: arvilo update", output.getvalue())

    def test_current_main_message_uses_arvilo_identity(self):
        latest = "a" * 40
        result = SimpleNamespace(
            status="current",
            current_commit=latest,
            latest_commit=latest,
            commit_url="https://github.com/Veriklar-Nexus/ARVILO/commit/" + latest,
            commit_message="Current Main revision",
            working_tree_dirty=False,
        )
        with tempfile.TemporaryDirectory() as temp, patch.object(cli, "ROOT", Path(temp)), patch(
            "core.control_center.update.orchestrator.check_for_main_updates",
            return_value=SimpleNamespace(main=result),
        ):
            output = io.StringIO()
            with redirect_stdout(output):
                code = cli._check_main_updates()
        self.assertEqual(code, 0)
        self.assertEqual(output.getvalue().strip(), "Great! Your ARVILO is up to date.")

    def test_available_main_update_can_be_cancelled_without_changes(self):
        latest = "b" * 40
        result = SimpleNamespace(
            status="available",
            current_commit="a" * 40,
            latest_commit=latest,
            commit_url="https://github.com/Veriklar-Nexus/ARVILO/commit/" + latest,
            commit_message="New Main revision",
            working_tree_dirty=False,
        )
        with tempfile.TemporaryDirectory() as temp, patch.object(cli, "ROOT", Path(temp)), patch(
            "core.control_center.update.orchestrator.check_for_main_updates",
            return_value=SimpleNamespace(main=result),
        ), patch.object(cli, "_read_update_selection_key", return_value="\x1b"), patch(
            "core.control_center.update.orchestrator.run_main_update"
        ) as updater:
            output = io.StringIO()
            with redirect_stdout(output):
                code = cli._check_main_updates()
        self.assertEqual(code, 0)
        self.assertIn("New Update Available.", output.getvalue())
        self.assertIn("Update cancelled. Nothing was changed.", output.getvalue())
        updater.assert_not_called()

    def test_confirmed_selection_runs_the_selected_action(self):
        action = Mock()
        output = io.StringIO()
        with patch.object(cli, "_read_update_selection_key", return_value="1"), redirect_stdout(output):
            code = cli._select_available_update("latest Main (bbbbbbbbbbbb)", update_action=action)
        self.assertEqual(code, 0)
        action.assert_called_once_with()


if __name__ == "__main__":
    unittest.main()