import os
import sys
from colorama import Fore, Style
from rich.console import Console
from rich.panel import Panel
from rich.prompt import Prompt
from rich.table import Table
from rich import box

from modules.subdomain_enum import enumerate_subdomains
from modules.dns_whois import perform_whois, perform_dns_enumeration
from modules.port_scanner import run_port_scan

console = Console()


def is_redirected():
    return not sys.stdout.isatty()


def show_banner():
    banner = """
██████╗ ███████╗ ██████╗ ██████╗ ███╗   ██╗██╗  ██╗
██╔══██╗██╔════╝██╔════╝██╔═══██╗████╗  ██║╚██╗██╔╝
██████╔╝█████╗  ██║     ██║   ██║██╔██╗ ██║ ╚███╔╝ 
██╔══██╗██╔══╝  ██║     ██║   ██║██║╚██╗██║ ██╔██╗ 
██║  ██║███████╗╚██████╗╚██████╔╝██║ ╚████║██╔╝ ██╗
╚═╝  ╚═╝╚══════╝ ╚═════╝ ╚═════╝ ╚═╝  ╚═══╝╚═╝  ╚═╝
"""

    console.print(Panel(banner, title="[bold green]ReconX[/bold green]", subtitle="Advanced Recon Framework", style="cyan"))


def show_menu():
    table = Table(title="Modules Loaded", box=box.ROUNDED)

    table.add_column("Module", style="cyan")
    table.add_column("Status", style="green")

    modules = [
        "Subdomain Enumeration",
        "WHOIS Lookup",
        "DNS Enumeration",
        "Port Scanning"
    ]

    for m in modules:
        table.add_row(m, "Loaded")

    console.print(table)


def print_summary(domain, output_dir):
    table = Table(title=f"Scan Summary: {domain}", box=box.ROUNDED)

    table.add_column("Module", style="cyan")
    table.add_column("Output File", style="green")

    files = [
        ("Subdomains Alive", "subdomains_alive.txt"),
        ("All Subdomains", "subdomains_all.txt"),
        ("WHOIS", "whois.txt"),
        ("DNS A", "dns_A.txt"),
        ("DNS MX", "dns_MX.txt"),
        ("DNS NS", "dns_NS.txt"),
        ("DNS TXT", "dns_TXT.txt"),
        ("Port Scan", "port_scan.txt"),
    ]

    for name, file in files:
        path = os.path.join(output_dir, file)
        if os.path.exists(path):
            table.add_row(name, path)

    console.print(table)


def main():
    silent = is_redirected()

    if not silent:
        show_banner()
        show_menu()

    # Input
    if silent:
        domain = input("Enter target domain: ").strip()
    else:
        domain = Prompt.ask("[bold yellow]➤ Enter target domain[/bold yellow]")

    if not domain:
        print("[!] Invalid domain")
        return

    output_dir = os.path.join("output", domain)
    os.makedirs(output_dir, exist_ok=True)

    wordlist_path = os.path.join("wordlists", "subdomains.txt")

    if not silent:
        console.print(f"\n[bold cyan][*] Output directory:[/bold cyan] {output_dir}\n")

    # Run modules
    enumerate_subdomains(domain, wordlist_path, output_dir)
    perform_whois(domain, output_dir)
    perform_dns_enumeration(domain, output_dir)
    run_port_scan(output_dir)

    # Summary
    if not silent:
        print_summary(domain, output_dir)
        console.print("\n[bold green][✔] Recon Completed Successfully![/bold green]\n")


if __name__ == "__main__":
    main()