import subprocess
import typer
from ..get_package_manager import get_package_manager


UPDATE_FLAGS = {
    "dnf": {"install": "install"},
    "apt": {"install": "install"},
    "pacman": {"install": "-S"},
    "zypper": {"install": "install"}
}

def install_main(package: str):

    pkg = get_package_manager()

    typer.echo("Search: "+ pkg + ": " + package)

    install_flags = UPDATE_FLAGS[pkg]["install"]

    arguments = ["sudo", pkg, install_flags, package]

    result = subprocess.run(
        arguments,
        stdin=None,
        stdout=None,
        stderr=None
    )
    typer.echo(result.stdout)
    typer.echo(result.stderr)