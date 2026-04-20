import dns.resolver
import whois
from colorama import Fore, Style
import os


def perform_whois(domain, output_dir):
    """
    Perform WHOIS lookup and save results.
    """
    print(f"{Fore.CYAN}[*] Performing WHOIS lookup...{Style.RESET_ALL}")

    try:
        w = whois.whois(domain)

        result = []
        for key, value in w.items():
            result.append(f"{key}: {value}")

        with open(os.path.join(output_dir, "whois.txt"), "w", encoding="utf-8") as f:
            f.write("\n".join(result))

        print(f"{Fore.GREEN}[+] WHOIS data saved.{Style.RESET_ALL}")

    except Exception as e:
        print(f"{Fore.RED}[!] WHOIS error: {e}{Style.RESET_ALL}")


def resolve_dns_record(domain, record_type):
    """
    Resolve DNS records safely.
    """
    try:
        answers = dns.resolver.resolve(domain, record_type)
        return [str(rdata) for rdata in answers]
    except Exception:
        return []


def perform_dns_enumeration(domain, output_dir):
    """
    Perform DNS enumeration for A, MX, NS, TXT records.
    """
    print(f"{Fore.CYAN}[*] Performing DNS enumeration...{Style.RESET_ALL}")

    records = {
        "A": resolve_dns_record(domain, "A"),
        "MX": resolve_dns_record(domain, "MX"),
        "NS": resolve_dns_record(domain, "NS"),
        "TXT": resolve_dns_record(domain, "TXT"),
    }

    for record_type, values in records.items():
        file_path = os.path.join(output_dir, f"dns_{record_type}.txt")

        with open(file_path, "w") as f:
            if values:
                f.write("\n".join(values))
            else:
                f.write("No records found")

    print(f"{Fore.GREEN}[+] DNS enumeration completed.{Style.RESET_ALL}")