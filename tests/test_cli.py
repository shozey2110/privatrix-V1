"""Tests for the Privatrix CLI."""

import subprocess
import sys

from typer.testing import CliRunner

from privatrix.cli import app

runner = CliRunner()


def test_help_output():
    """Test that the CLI responds successfully to --help."""
    result = runner.invoke(app, ["--help"])
    assert result.exit_code == 0
    assert "Privatrix" in result.output
    assert "version" in result.output.lower()
    assert "help" in result.output.lower()


def test_version_output():
    """Test that the version option displays 0.1.0."""
    result = runner.invoke(app, ["--version"])
    assert result.exit_code == 0
    assert "0.1.0" in result.output


def test_no_arguments():
    """Test that the CLI runs without arguments and shows the welcome message."""
    result = runner.invoke(app, [])
    assert result.exit_code == 0
    assert "Welcome to Privatrix V1" in result.output


def test_version_command():
    """Test that the version command works."""
    result = runner.invoke(app, ["version"])
    assert result.exit_code == 0
    assert "0.1.0" in result.output


def test_help_command():
    """Test that the help command works."""
    result = runner.invoke(app, ["help"])
    assert result.exit_code == 0
    assert "Available commands" in result.output
