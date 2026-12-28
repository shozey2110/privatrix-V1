"""CLI entry point for Privatrix."""

import typer

app = typer.Typer(help="Privatrix V1 - Personal data discovery and removal assistant.")


@app.callback()
def main():
    """Welcome message for the application."""
    print("Welcome to Privatrix V1!")


@app.command()
def version():
    """Display the current version."""
    from . import __version__

    typer.echo(f"Version: {__version__}")


@app.command()
def help_command():
    """Display detailed help information."""
    typer.echo("Privatrix V1 - Personal data discovery and removal assistant")
    typer.echo("")
    typer.echo("Available commands:")
    typer.echo("  version  Show the current version")
    typer.echo("  help     Show this help message")
