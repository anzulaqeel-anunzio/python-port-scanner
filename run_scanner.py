# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel

import argparse
import sys
import os

# Add current dir to path
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from scanner.core import PortScanner

def main():
    parser = argparse.ArgumentParser(description="Multi-threaded Network Port Scanner")
    parser.add_argument("target", help="Target hostname or IP address")
    parser.add_argument("--all", "-a", action="store_true", help="Scan range 1-1024 instead of common ports")
    parser.add_argument("--range", "-r", help="Custom range (e.g., 20-100)")
    parser.add_argument("--threads", "-t", type=int, default=50, help="Number of threads (default: 50)")

    args = parser.parse_args()

    ports = None
    if args.range:
        try:
            start, end = map(int, args.range.split('-'))
            ports = list(range(start, end + 1))
        except ValueError:
            print("Error: Invalid range format. Use start-end (e.g., 1-100).")
            sys.exit(1)
    elif args.all:
        ports = list(range(1, 1025))

    print(f"Scanning target: {args.target}")
    if ports:
        print(f"Scanning {len(ports)} ports using {args.threads} threads...")
    else:
        print(f"Scanning common ports using {args.threads} threads...")

    scanner = PortScanner(args.target, ports)
    open_ports, ip_or_error = scanner.run_scan(threads=args.threads)

    if open_ports is None:
        print(ip_or_error)
        sys.exit(1)

    print(f"\nScan complete for {args.target} ({ip_or_error})")
    print("-" * 40)
    if open_ports:
        print("OPEN PORTS:")
        for port in open_ports:
            print(f"  [+] {port}/tcp")
    else:
        print("No open ports found (in tested range).")
    print("-" * 40)

if __name__ == "__main__":
    main()

# Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742. Linkedin Profile: linkedin.com/in/anzulaqeel
