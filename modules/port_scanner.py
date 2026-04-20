import socket
from concurrent.futures import ThreadPoolExecutor, as_completed
from colorama import Fore, Style
import os


DEFAULT_PORTS = [
    21, 22, 23, 25, 53,
    80, 110, 111, 135, 139,
    143, 443, 445, 993, 995,
    1723, 3306, 3389, 5900, 8080
]


def load_alive_subdomains(file_path):
    """
    Load alive subdomains and extract hostnames.
    """
    subdomains = []

    try:
        with open(file_path, "r") as f:
            for line in f:
                url = line.strip().split(" ")[0]
                domain = url.replace("http://", "").replace("https://", "")
                subdomains.append(domain)
    except Exception as e:
        print(f"{Fore.RED}[!] Error loading subdomains: {e}{Style.RESET_ALL}")

    return list(set(subdomains))


def scan_port(host, port, timeout=2):
    """
    Scan a single port safely.
    """
    try:
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as sock:
            sock.settimeout(timeout)
            result = sock.connect_ex((host, port))
            if result == 0:
                return port
    except:
        return None


def scan_host_ports(host, ports, threads=30):
    """
    Scan ports on a host safely.
    """
    open_ports = []

    try:
        socket.gethostbyname(host)
    except:
        return []

    with ThreadPoolExecutor(max_workers=threads) as executor:
        futures = [executor.submit(scan_port, host, port) for port in ports]

        for future in as_completed(futures, timeout=20):
            try:
                result = future.result(timeout=3)
                if result:
                    open_ports.append(result)
            except:
                continue

    return sorted(open_ports)


def run_port_scan(output_dir, ports=None):
    """
    Run port scanning on alive subdomains.
    """
    print(f"{Fore.CYAN}[*] Starting port scanning...{Style.RESET_ALL}")

    alive_file = os.path.join(output_dir, "subdomains_alive.txt")

    if not os.path.exists(alive_file):
        print(f"{Fore.RED}[!] Alive subdomains file not found.{Style.RESET_ALL}")
        return

    targets = load_alive_subdomains(alive_file)

    if not targets:
        print(f"{Fore.RED}[!] No alive subdomains found.{Style.RESET_ALL}")
        return

    ports_to_scan = ports if ports else DEFAULT_PORTS

    results = []

    for target in targets:
        print(f"{Fore.YELLOW}[*] Scanning {target}...{Style.RESET_ALL}")

        open_ports = scan_host_ports(target, ports_to_scan)

        if open_ports:
            result_line = f"{target} -> Open Ports: {', '.join(map(str, open_ports))}"
            results.append(result_line)
            print(f"{Fore.GREEN}[+] {result_line}{Style.RESET_ALL}")
        else:
            print(f"{Fore.RED}[-] No open ports on {target}{Style.RESET_ALL}")

    with open(os.path.join(output_dir, "port_scan.txt"), "w") as f:
        if results:
            f.write("\n".join(results))
        else:
            f.write("No open ports found")

    print(f"{Fore.CYAN}[*] Port scanning completed.{Style.RESET_ALL}")