"""Tests for Qivra's initial startup and welcome experience."""
from __future__ import annotations

import io
import unittest
from contextlib import redirect_stdout
from unittest.mock import patch

from arvilo_agents.qivra import Qivra
from core.control_center.core.cli import main as cli


class QivraTests(unittest.TestCase):
    def test_welcome_identifies_qivra_and_invites_user(self):
        message = Qivra().welcome_message()

        self.assertIn("I'm Qivra", message)
        self.assertIn("Main Brain of ARVILO", message)
        self.assertIn("Welcome to ARVILO.", message)

    def test_start_displays_welcome_and_returns_success(self):
        output = io.StringIO()

        with redirect_stdout(output):
            result = Qivra().start()

        self.assertEqual(result, 0)
        self.assertIn("Hello! I'm Qivra", output.getvalue())

    def test_arvilo_start_dispatches_to_qivra_after_readiness_check(self):
        output = io.StringIO()

        with patch.object(cli, "check_session_environment", return_value=(True, "")), \
             redirect_stdout(output):
            result = cli.start_arvilo()

        self.assertEqual(result, 0)
        self.assertIn("Hello! I'm Qivra", output.getvalue())


if __name__ == "__main__":
    unittest.main()
