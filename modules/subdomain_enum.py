import requests
from concurrent.futures import ThreadPoolExecutor, as_completed
from colorama import Fore, Style
from rich.progress import Progress
import os


def load_wordlist(wordlist_path):
    """
    Load subdomains from a wordlist file.
    Supports very large files (100k+ lines).
    """
    try:
        with open(wordlist_path, "r") as file:
            return [line.strip() for line in file if line.strip()]
    except Exception as e:
        print(f"{Fore.RED}Error loading wordlist: {e}{Style.RESET_ALL}")
        return []


def check_subdomain(subdomain, domain, timeout=3):
    """
    Check if a subdomain is alive using HTTP and HTTPS.
    """
    urls = [
        f"http://{subdomain}.{domain}",
        f"https://{subdomain}.{domain}"
    ]

    for url in urls:
        try:
            response = requests.get(url, timeout=timeout)
            return url, response.status_code
        except requests.RequestException:
            continue

    return None


def enumerate_subdomains(domain, wordlist_path, output_dir, threads=50):
    """
    Perform subdomain enumeration using threading for speed.
    Saves results into files.
    """
    print(f"{Fore.CYAN}[*] Starting subdomain enumeration...{Style.RESET_ALL}")

    subdomains = load_wordlist(wordlist_path)

    if not subdomains:
        print(f"{Fore.RED}[!] No subdomains loaded.{Style.RESET_ALL}")
        return

    found = []
    all_checked = []

    os.makedirs(output_dir, exist_ok=True)

    with Progress() as progress:
        task = progress.add_task("[green]Scanning...", total=len(subdomains))

        with ThreadPoolExecutor(max_workers=threads) as executor:
            futures = {
                executor.submit(check_subdomain, sub, domain): sub
                for sub in subdomains
            }

            for future in as_completed(futures):
                sub = futures[future]
                result = future.result()

                full_sub = f"{sub}.{domain}"
                all_checked.append(full_sub)

                if result:
                    url, status = result
                    found.append(f"{url} [{status}]")
                    print(f"{Fore.GREEN}[+] {url} [{status}]{Style.RESET_ALL}")

                progress.update(task, advance=1)

    # Save results
    with open(os.path.join(output_dir, "subdomains_alive.txt"), "w") as f:
        f.write("\n".join(found))

    with open(os.path.join(output_dir, "subdomains_all.txt"), "w") as f:
        f.write("\n".join(all_checked))

    print(f"{Fore.CYAN}[*] Subdomain enumeration completed.{Style.RESET_ALL}")