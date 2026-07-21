from rich.console import Console
from rich.panel import Panel

console = Console()


def show_banner():
    banner = r"""
██╗    ██╗ ██████╗ ██╗     ███████╗███████╗ ██████╗ █████╗ ███╗   ██╗
██║    ██║██╔═══██╗██║     ██╔════╝██╔════╝██╔════╝██╔══██╗████╗  ██║
██║ █╗ ██║██║   ██║██║     █████╗  ███████╗██║     ███████║██╔██╗ ██║
██║███╗██║██║   ██║██║     ██╔══╝  ╚════██║██║     ██╔══██║██║╚██╗██║
╚███╔███╔╝╚██████╔╝███████╗██║     ███████║╚██████╗██║  ██║██║ ╚████║
 ╚══╝╚══╝  ╚═════╝ ╚══════╝╚═╝     ╚══════╝ ╚═════╝╚═╝  ╚═╝╚═╝  ╚═══╝
"""

    console.print(
    Panel.fit(
        f"[bold cyan]{banner}[/bold cyan]\n"
        "[bold green]Fast Network Scanner & CVE Correlation[/bold green]\n"
        "[white]Version 1.0.0[/white]\n"
        "[dim]For authorized security testing only.[/dim]",
        border_style="cyan"
    )
)