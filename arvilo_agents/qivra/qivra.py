"""Qivra's initial application entry point and welcome experience."""
from __future__ import annotations

from collections.abc import Callable


class Qivra:
    """Represent Qivra, the CEO / Main Brain of ARVILO."""

    def welcome_message(self) -> str:
        """Return Qivra's initial user-facing welcome."""
        return (
            "Hello! I'm Qivra, the Main Brain of ARVILO.\n"
            "Welcome to ARVILO. I'm glad you're here."
        )

    def start(self, *, output: Callable[[str], object] = print) -> int:
        """Display the welcome and complete the initial startup step."""
        output(self.welcome_message())
        return 0


def start_qivra() -> int:
    """Start Qivra using the standard console output."""
    return Qivra().start()
