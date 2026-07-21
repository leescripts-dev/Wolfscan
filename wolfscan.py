#!/usr/bin/env python3

import argparse

from banner import show_banner
from resolver import resolve_target
from scanner import scanner_target
from cve_lookup import lookup_cves

from rich.console import Console
from rich.table import Table


def main():

    console = Console()

    # ---------------- Banner ---------------- #

    show_banner()

    # ---------------- CLI ---------------- #

    parser = argparse.ArgumentParser(
        prog="wolfscan",
        description="Fast Network Scanner & CVE Correlation"
    )

    parser.add_argument(
        "target",
        help="Target domain or IP address"
    )

    parser.add_argument(
        "-p",
        "--ports",
        default="1-1000",
        help="Ports to scan (Default: 1-1000)"
    )

    parser.add_argument(
        "--no-cve",
        action="store_true",
        help="Disable CVE correlation"
    )

    parser.add_argument(
        "-v",
        "--version",
        action="version",
        version="WolfScan v1.0.0"
    )

    args = parser.parse_args()

    target = args.target

    # ---------------- Resolve ---------------- #

    with console.status("[bold cyan][1/3] Resolving target..."):
        ip = resolve_target(target)

    console.print(f"[green]✓[/green] Target resolved: [bold]{ip}[/bold]")

    # ---------------- Scan ---------------- #

    with console.status("[bold cyan][2/3] Scanning ports..."):
        results = scanner_target(ip, args.ports)

    console.print("[green]✓[/green] Port scan completed")

    # ---------------- Scan Table ---------------- #

    table = Table(title="🐺 WolfScan Results")

    table.add_column("Port", justify="center", style="cyan")
    table.add_column("State", justify="center", style="green")
    table.add_column("Service", style="yellow")
    table.add_column("Product", style="magenta")
    table.add_column("Version", style="blue")

    # ---------------- CVE Table ---------------- #

    cve_table = Table(title="🚨 Detected Vulnerabilities")

    cve_table.add_column("CVE", style="bold red")
    cve_table.add_column("Severity", justify="center")
    cve_table.add_column("CVSS", justify="center")
    cve_table.add_column("Port", justify="center")

    # ---------------- Cache ---------------- #

    cve_cache = {}
    displayed_cves = set()

    open_ports = 0

    with console.status("[bold yellow][3/3] Correlating vulnerabilities..."):

        for host in results.all_hosts():

            for port in results[host].all_tcp():

                service = results[host]["tcp"][port]

                product = service.get("product") or "-"
                version = service.get("version") or "-"
                service_name = service.get("name") or "-"

                if service["state"] == "open":
                    open_ports += 1

                table.add_row(
                    str(port),
                    service["state"],
                    service_name,
                    product,
                    version
                )

                if args.no_cve:
                    continue

                if product == "-" or version == "-":
                    continue

                key = (product, version)

                if key not in cve_cache:
                    cve_cache[key] = lookup_cves(product, version)

                for vuln in cve_cache[key]:

                    if vuln["cve"] in displayed_cves:
                        continue

                    displayed_cves.add(vuln["cve"])

                    severity = vuln["severity"]

                    if severity == "CRITICAL":
                        severity = "[bold red]CRITICAL[/bold red]"
                    elif severity == "HIGH":
                        severity = "[red]HIGH[/red]"
                    elif severity == "MEDIUM":
                        severity = "[yellow]MEDIUM[/yellow]"
                    elif severity == "LOW":
                        severity = "[green]LOW[/green]"
                    else:
                        severity = "[white]UNKNOWN[/white]"

                    cve_table.add_row(
                        vuln["cve"],
                        severity,
                        str(vuln["score"]),
                        str(port)
                    )

    # ---------------- Output ---------------- #

    console.print()
    console.print(table)

    if not args.no_cve:

        if cve_table.row_count > 0:
            console.print()
            console.print(cve_table)
        else:
            console.print("\n[bold green]✓ No known CVEs found.[/bold green]")

    # ---------------- Summary ---------------- #

    summary = Table(title="📊 Scan Summary")

    summary.add_column("Metric", style="cyan")
    summary.add_column("Value", style="green")

    summary.add_row("Target", target)
    summary.add_row("Resolved IP", ip)
    summary.add_row("Open Ports", str(open_ports))
    summary.add_row("Unique CVEs", str(len(displayed_cves)))
    summary.add_row("Port Range", args.ports)

    console.print()
    console.print(summary)

    # ---------------- Footer ---------------- #

    console.print()
    console.rule(style="cyan")
    console.print(
        "[bold cyan]WolfScan v1.0.0[/bold cyan] • "
        "[green]github.com/leescripts-dev/WolfScan[/green]",
        justify="center"
    )
    console.rule(style="cyan")


if __name__ == "__main__":
    main()