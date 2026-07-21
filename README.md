<div align="center">

```text
██╗    ██╗ ██████╗ ██╗     ███████╗███████╗ ██████╗ █████╗ ███╗   ██╗
██║    ██║██╔═══██╗██║     ██╔════╝██╔════╝██╔════╝██╔══██╗████╗  ██║
██║ █╗ ██║██║   ██║██║     █████╗  ███████╗██║     ███████║██╔██╗ ██║
██║███╗██║██║   ██║██║     ██╔══╝  ╚════██║██║     ██╔══██║██║╚██╗██║
╚███╔███╔╝╚██████╔╝███████╗██║     ███████║╚██████╗██║  ██║██║ ╚████║
 ╚══╝╚══╝  ╚═════╝ ╚══════╝╚═╝     ╚══════╝ ╚═════╝╚═╝  ╚═╝╚═╝  ╚═══╝
```

# 🐺 WolfScan

### Fast Network Scanner with CVE Correlation

Resolve • Scan • Correlate • Report

![Python](https://img.shields.io/badge/Python-3.9+-blue)
![License](https://img.shields.io/badge/License-MIT-green)
![Version](https://img.shields.io/badge/Version-v1.0.0-success)
![Platform](https://img.shields.io/badge/Platform-Linux-lightgrey)

</div>

---

## Overview

WolfScan is a lightweight command-line network scanner built in Python that combines **Nmap service detection** with **real-time CVE correlation**.

Given a target, WolfScan:

- Resolves the domain to an IP address
- Scans for open ports
- Detects running services and software versions
- Queries the Vulners API for known vulnerabilities
- Displays everything in a clean Rich-powered terminal interface

The project was built as a learning exercise in networking, Python, APIs, and cybersecurity automation.

---

# Demo

> Replace this GIF after recording one.

<p align="center">
<img src="screenshots/wolf_demo.gif" width="900">
</p>

---

# Screenshots

## Startup Banner

<p align="center">
<img src="screenshots/banner.png" width="900">
</p>

---

## Service Detection

<p align="center">
<img src="screenshots/services.png" width="900">
</p>

---

## CVE Correlation

<p align="center">
<img src="screenshots/cves.png" width="900">
</p>

---

# Features

- Resolve domains to IP addresses
- Fast Nmap service and version detection
- CVE lookup using the Vulners API
- Rich terminal UI
- Progress indicators
- Custom port scanning
- Optional CVE lookup
- Modular architecture
- Easy CLI interface

---

# How It Works

```text
           User
             │
             ▼
      wolfscan target
             │
             ▼
      Resolve Domain
             │
             ▼
        Run Nmap Scan
             │
             ▼
    Detect Services & Versions
             │
             ▼
     Query Vulners API
             │
             ▼
      Extract CVEs
             │
             ▼
      Display Results
```

---

# Project Structure

```
WolfScan/
│
├── wolfscan.py          # Main application
├── banner.py            # Startup banner
├── resolver.py          # Domain → IP resolution
├── scanner.py           # Nmap wrapper
├── cve_lookup.py        # Vulners API integration
│
├── requirements.txt
├── setup.py
├── README.md
├── LICENSE
├── .env.example
└── screenshots/
```

---

# Installation

## Clone the repository

```bash
git clone https://github.com/leescripts-dev/WolfScan.git

cd WolfScan
```

---

## Create a virtual environment

```bash
python3 -m venv venv

source venv/bin/activate
```

---

## Install dependencies

```bash
pip install -r requirements.txt
```

---

## Install WolfScan

```bash
pip install -e .
```

---

# Requirements

- Python 3.9+
- Nmap installed

### Ubuntu

```bash
sudo apt install nmap
```

### macOS

```bash
brew install nmap
```

---

# Configuration

Create a `.env` file.

```env
VULNERS_API_KEY=your_api_key_here
```

Get a free API key from

https://vulners.com/

---

# Usage

## Basic Scan

```bash
wolfscan scanme.nmap.org
```

---

## Scan Specific Ports

```bash
wolfscan scanme.nmap.org -p 22,80,443
```

---

## Disable CVE Lookup

```bash
wolfscan scanme.nmap.org --no-cve
```

---

## Show Version

```bash
wolfscan --version
```

---

## Help

```bash
wolfscan -h
```

---

# Example Output

```text
✓ Target resolved: 45.33.32.156

Scanning...

┌──────┬────────┬─────────┬────────────┬───────────┐
│ Port │ State  │ Service │ Product    │ Version   │
├──────┼────────┼─────────┼────────────┼───────────┤
│ 22   │ open   │ ssh     │ OpenSSH    │ 6.6.1p1   │
│ 80   │ open   │ http    │ Apache     │ 2.4.7     │
└──────┴────────┴─────────┴────────────┴───────────┘

Detected CVEs

• CVE-2016-1908
• CVE-2016-3115
```

---

# Technologies Used

- Python
- Nmap
- python-nmap
- Rich
- Requests
- python-dotenv
- Vulners API

---

# Roadmap

- JSON Export
- HTML Reports
- PDF Reports
- Threaded Scanning
- Banner Grabbing
- UDP Scanning
- OS Detection
- CPE-based Vulnerability Matching
- Shodan Integration
- CVSS-based Risk Summary

---

# Disclaimer

This tool is intended **only for educational purposes and authorized security testing**.

Do **not** scan systems or networks without explicit permission from the owner.

The author assumes no responsibility for misuse or damage caused by this software.

---

# Contributing

Contributions are welcome.

If you have ideas for improvements or find a bug:

1. Fork the repository
2. Create a feature branch
3. Commit your changes
4. Open a Pull Request

---

# License

This project is licensed under the MIT License.

See the `LICENSE` file for details.

---

<div align="center">

### Built with ❤️ using Python

**Lee**

GitHub: https://github.com/leescripts-dev

Follow **@buildingwithlee** for more Python, networking, and cybersecurity projects.

</div>