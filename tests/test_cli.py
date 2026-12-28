"""Tests for the Privatrix CLI."""

import subprocess
import sys


def test_help_output():
    """Test that the CLI responds successfully to --help."""
    result = subprocess.run(
        [sys.executable, "-m", "privatrix.cli", "--help"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, f"Exit code was {result.returncode}, stderr: {result.stderr}"
    assert "Privatrix" in result.stdout
    assert "version" in result.stdout.lower()
    assert "help" in result.stdout.lower()


def test_version_output():
    """Test that the version option displays 0.1.0."""
    result = subprocess.run(
        [sys.executable, "-m", "privatrix.cli", "version"],
        capture_output=True,
        text=True,
    )
    assert result.returncode == 0, f"Exit code was {result.returncode}, stderr: {result.stderr}"
    assert "0.1.0" in result.stdout
