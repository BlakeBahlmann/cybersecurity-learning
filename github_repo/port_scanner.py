"""
port_scanner.py
---------------
A simple TCP port scanner built with Python's socket library.

Author:  Blake Bahlmann | UTS Student ID: 26086393
Purpose: Professional Learning Plan Goal 3 — DevSecOps & Secure Software Integration
Date:    March 2026

IMPORTANT — ETHICAL USE NOTICE:
This tool is intended for use ONLY on systems you own or have explicit written
permission to scan. Unauthorised port scanning may be illegal under the Australian
Criminal Code Act 1995 (s.478.1) and equivalent state legislation.
Always obtain written authorisation before scanning any system.

Usage:
    python port_scanner.py <target> [--start-port N] [--end-port N] [--timeout N]

Examples:
    python port_scanner.py 127.0.0.1
    python port_scanner.py 192.168.1.1 --start-port 1 --end-port 1024
    python port_scanner.py scanme.nmap.org --start-port 20 --end-port 100 --timeout 0.5
"""

import socket
import argparse
import sys
from datetime import datetime


# -----------------------------------------------------------------
# Common port reference dictionary
# Maps well-known port numbers to their associated service names.
# Useful for adding context to scan results.
# -----------------------------------------------------------------
COMMON_PORTS = {
    21:   "FTP",
    22:   "SSH",
    23:   "Telnet",
    25:   "SMTP",
    53:   "DNS",
    80:   "HTTP",
    110:  "POP3",
    135:  "RPC",
    139:  "NetBIOS",
    143:  "IMAP",
    443:  "HTTPS",
    445:  "SMB",
    3306: "MySQL",
    3389: "RDP",
    5432: "PostgreSQL",
    5900: "VNC",
    6379: "Redis",
    8080: "HTTP-Alt",
    8443: "HTTPS-Alt",
    27017:"MongoDB",
}


def resolve_target(target: str) -> str:
    """
    Resolve a hostname to an IP address.
    Returns the IP string, or exits with an error if resolution fails.
    """
    try:
        ip = socket.gethostbyname(target)
        return ip
    except socket.gaierror:
        print(f"[ERROR] Could not resolve hostname: {target}")
        sys.exit(1)


def scan_port(ip: str, port: int, timeout: float) -> bool:
    """
    Attempt a TCP connection to ip:port.
    Returns True if the port is open, False otherwise.
    """
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        result = sock.connect_ex((ip, port))
        sock.close()
        return result == 0  # 0 means connection succeeded (port open)
    except socket.error:
        return False


def get_banner(ip: str, port: int, timeout: float) -> str:
    """
    Attempt to grab a service banner from an open port.
    Returns the banner string if available, otherwise an empty string.
    Banner grabbing helps identify the service version running on a port.
    """
    try:
        sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        sock.settimeout(timeout)
        sock.connect((ip, port))
        # Send a generic HTTP-style request to prompt a response
        sock.send(b"HEAD / HTTP/1.0\r\n\r\n")
        banner = sock.recv(1024).decode("utf-8", errors="ignore").strip()
        sock.close()
        return banner[:80] if banner else ""  # Truncate long banners
    except Exception:
        return ""


def run_scan(target: str, start_port: int, end_port: int, timeout: float, grab_banners: bool):
    """
    Main scanning function. Iterates through the port range and reports open ports.
    """
    ip = resolve_target(target)
    open_ports = []

    print("=" * 60)
    print(f"  Port Scanner — Blake Bahlmann | 26086393")
    print("=" * 60)
    print(f"  Target   : {target} ({ip})")
    print(f"  Range    : {start_port} – {end_port}")
    print(f"  Timeout  : {timeout}s per port")
    print(f"  Started  : {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}")
    print("=" * 60)

    total_ports = end_port - start_port + 1
    scanned = 0

    for port in range(start_port, end_port + 1):
        scanned += 1

        # Simple progress indicator every 100 ports
        if scanned % 100 == 0 or scanned == total_ports:
            pct = (scanned / total_ports) * 100
            print(f"  Progress: {scanned}/{total_ports} ports ({pct:.0f}%)", end="\r")

        if scan_port(ip, port, timeout):
            service = COMMON_PORTS.get(port, "Unknown")
            banner = ""
            if grab_banners:
                banner = get_banner(ip, port, timeout)

            open_ports.append({
                "port": port,
                "service": service,
                "banner": banner
            })

    # Clear the progress line
    print(" " * 60, end="\r")

    # --- Results ---
    print(f"\n  Scan complete at {datetime.now().strftime('%H:%M:%S')}")
    print(f"  {len(open_ports)} open port(s) found out of {total_ports} scanned.\n")

    if open_ports:
        print(f"  {'PORT':<8} {'SERVICE':<15} {'BANNER'}")
        print(f"  {'-'*7} {'-'*14} {'-'*35}")
        for entry in open_ports:
            banner_display = entry["banner"][:35] if entry["banner"] else "-"
            print(f"  {entry['port']:<8} {entry['service']:<15} {banner_display}")
    else:
        print("  No open ports detected in the specified range.")

    print("\n" + "=" * 60)

    # Security notes for common open ports
    flagged = [p for p in open_ports if p["port"] in [21, 23, 135, 139, 445, 3389, 5900]]
    if flagged:
        print("\n  [!] SECURITY NOTES — Potentially risky open ports detected:")
        notes = {
            21:   "FTP transmits credentials in plaintext. Use SFTP instead.",
            23:   "Telnet transmits all data in plaintext. Replace with SSH.",
            135:  "RPC endpoint mapper — often targeted in Windows exploits.",
            139:  "NetBIOS — legacy protocol, disable if not required.",
            445:  "SMB — keep patched; was exploited by WannaCry/EternalBlue.",
            3389: "RDP — restrict access, enforce MFA, keep patched.",
            5900: "VNC — often lacks strong authentication. Restrict to VPN.",
        }
        for entry in flagged:
            note = notes.get(entry["port"], "")
            print(f"  Port {entry['port']} ({entry['service']}): {note}")
        print()

    return open_ports


def parse_args():
    parser = argparse.ArgumentParser(
        description="Simple TCP port scanner for educational/authorised use only.",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=(
            "Examples:\n"
            "  python port_scanner.py 127.0.0.1\n"
            "  python port_scanner.py 192.168.1.1 --start-port 1 --end-port 1024\n"
            "  python port_scanner.py scanme.nmap.org --timeout 0.5 --banners\n\n"
            "LEGAL NOTICE: Only scan systems you own or have explicit permission to scan."
        )
    )
    parser.add_argument("target", help="Target IP address or hostname")
    parser.add_argument(
        "--start-port", type=int, default=1,
        help="First port to scan (default: 1)"
    )
    parser.add_argument(
        "--end-port", type=int, default=1024,
        help="Last port to scan (default: 1024)"
    )
    parser.add_argument(
        "--timeout", type=float, default=1.0,
        help="Connection timeout in seconds (default: 1.0)"
    )
    parser.add_argument(
        "--banners", action="store_true",
        help="Attempt to grab service banners from open ports"
    )
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()

    # Input validation
    if not (1 <= args.start_port <= 65535):
        print("[ERROR] Start port must be between 1 and 65535.")
        sys.exit(1)
    if not (1 <= args.end_port <= 65535):
        print("[ERROR] End port must be between 1 and 65535.")
        sys.exit(1)
    if args.start_port > args.end_port:
        print("[ERROR] Start port must be less than or equal to end port.")
        sys.exit(1)
    if not (0.1 <= args.timeout <= 10.0):
        print("[ERROR] Timeout must be between 0.1 and 10.0 seconds.")
        sys.exit(1)

    run_scan(
        target=args.target,
        start_port=args.start_port,
        end_port=args.end_port,
        timeout=args.timeout,
        grab_banners=args.banners
    )
