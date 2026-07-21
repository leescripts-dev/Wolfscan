# 🐺 WolfScan

> A fast Python-based network scanner that combines Nmap service detection with CVE correlation using the Vulners API.

![Python](https://img.shields.io/badge/Python-3.9+-blue.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)
![Status](https://img.shields.io/badge/Status-v1.0.0-success.svg)

---

## Overview

WolfScan is a command-line tool that automates reconnaissance by:

- Resolving a domain name to an IP address
- Scanning open ports using Nmap
- Detecting running services and software versions
- Looking up known CVEs using the Vulners API
- Displaying results in clean Rich terminal tables

Built as a learning project for Python, networking, APIs, and cybersecurity automation.

---

## Features

- Domain → IP resolution
- Nmap service & version detection
- CVE correlation using Vulners
- Rich terminal UI
- Progress indicators
- CLI arguments
- Custom port scanning
- Optional CVE lookup
- Modular codebase

---

## Project Structure

```
wolfscan/
│
├── wolfscan.py          # Main application
├── banner.py            # Startup banner
├── resolver.py          # Domain resolution
├── scanner.py           # Nmap wrapper
├── cve_lookup.py        # Vulners API integration
│
├── requirements.txt
├── setup.py
├── README.md
├── LICENSE
├── .env.example
└── .gitignore
```

---

## Installation

### Clone the repository

```bash
git clone https://github.com/leescripts-dev/WolfScan.git
cd WolfScan
```

### Create a virtual environment

```bash
python3 -m venv venv
source venv/bin/activate
```

### Install dependencies

```bash
pip install -r requirements.txt
```

### Install WolfScan

```bash
pip install -e .
```

---

## Requirements

- Python 3.9+
- Nmap installed on your system

### Ubuntu/Debian

```bash
sudo apt install nmap
```

### macOS

```bash
brew install nmap
```

---

## Configuration

Create a `.env` file.

```env
VULNERS_API_KEY=your_api_key_here
```

You can obtain a free API key from:

https://vulners.com/

---

## Usage

### Basic Scan

```bash
wolfscan scanme.nmap.org
```

### Scan specific ports

```bash
wolfscan scanme.nmap.org -p 22,80,443
```

### Disable CVE lookup

```bash
wolfscan scanme.nmap.org --no-cve
```

### Version

```bash
wolfscan --version
```

### Help

```bash
wolfscan -h
```

---

## Example Workflow

```
Target
   │
   ▼
Resolve Domain
   │
   ▼
Run Nmap Scan
   │
   ▼
Detect Services
   │
   ▼
Lookup CVEs
   │
   ▼
Display Results
```

---

## Example Output

```
✓ Target resolved: 45.33.32.156

┌──────┬────────┬─────────┬────────────┬───────────┐
│ Port │ State  │ Service │ Product    │ Version   │
├──────┼────────┼─────────┼────────────┼───────────┤
│ 22   │ open   │ ssh     │ OpenSSH    │ 6.6.1p1   │
│ 80   │ open   │ http    │ Apache     │ 2.4.7     │
└──────┴────────┴─────────┴────────────┴───────────┘

Detected CVEs:
• CVE-XXXX-XXXX
• CVE-YYYY-YYYY
```

---

## Tech Stack

- Python
- Nmap
- python-nmap
- Rich
- Requests
- python-dotenv
- Vulners API

---

## Roadmap

- JSON export
- HTML/PDF reports
- CPE-based vulnerability matching
- UDP scanning
- Threaded scanning
- Banner grabbing
- OS detection
- Shodan integration

---

## Disclaimer

This project is intended **only for educational purposes and authorized security testing**.

Do **not** scan systems without explicit permission.

The author is not responsible for any misuse of this software.

---

## License

This project is licensed under the MIT License.

---

## Author

**Lee**

GitHub: https://github.com/leescripts-dev

Follow the project for more Python and cybersecurity tools.
