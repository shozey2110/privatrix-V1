"""CLI entry point for Privatrix."""

import typer

from . import __version__

app = typer.Typer(
    name="privatrix",
    help="Privatrix V1 - Personal data discovery and removal assistant.",
    add_completion=False,
)


@app.callback()
def main(ctx: typer.Context, version: bool = False):
    """Welcome message for the application."""
    if version:
        typer.echo(f"Version: {__version__}")
        ctx.exit()

    # Only print welcome message if no subcommand is invoked
    if ctx.invoked_subcommand is None:
        typer.echo(f"Welcome to Privatrix V1! [v{__version__}]")


@app.command()
def version():
    """Display the current version."""
    typer.echo(f"Version: {__version__}")


@app.command()
def help_command():
    """Display detailed help information."""
    typer.echo("Privatrix V1 - Personal data discovery and removal assistant")
    typer.echo("")
    typer.echo("Available commands:")
    typer.echo("  version  Show the current version")
    typer.echo("  help     Show this help message")
    typer.echo("")
    typer.echo("Use 'privatrix <command> --help' for more information on a specific command.")
