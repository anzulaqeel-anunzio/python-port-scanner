# Network Port Scanner

A fast, multi-threaded TCP port scanner written in pure Python. Useful for network administrators and developers to check for open ports on a target machine.

<!-- Developed for Anunzio International by Anzul Aqeel. Contact +971545822608 or +971585515742 -->

## Features

*   **Multi-threaded**: fast scanning capability by analyzing multiple ports simultaneously.
*   **Flexible Targets**: Scan standard ports, common privileged ports (1-1024), or a custom range.
*   **DNS Resolution**: Automatically resolves hostnames to IPs.

## Usage

```bash
python run_scanner.py [target] [options]
```

### Options

*   `--all`, `-a`: Scan ports 1-1024.
*   `--range`, `-r`: Scan a specific range (e.g., `80-100`).
*   `--threads`: Set the number of threads (default: 50).

### Examples

**1. Quick Scan (Common Ports)**
```bash
python run_scanner.py scanme.nmap.org
```

**2. Scan Specific Range**
```bash
python run_scanner.py 192.168.1.1 -r 1-100
```

**3. Intense Scan (High Threads)**
```bash
python run_scanner.py localhost --all --threads 100
```

## Requirements

*   Python 3.x

## Disclaimer

This tool is for educational and administrative use only. Do not scan networks or devices you do not own or have permission to test.

## Contributing

Developed for Anunzio International by Anzul Aqeel.
Contact: +971545822608 or +971585515742

## License

MIT License. See [LICENSE](LICENSE) for details.


---
### 🔗 Part of the "Ultimate Utility Toolkit"
This tool is part of the **[Anunzio International Utility Toolkit](https://github.com/anzulaqeel-anunzio/ultimate-utility-toolkit)**.
Check out the full collection of **180+ developer tools, scripts, and templates** in the master repository.

Developed for Anunzio International by Anzul Aqeel.
