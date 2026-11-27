<div align="center">

# NetLens
![NetLens](ui/assets/logosite.png)

**Nmap was blind. NetLens sees.**

![Python](https://img.shields.io/badge/Python-3.11+-ff4d5f?style=flat-square&logo=python&logoColor=black)
![Platform](https://img.shields.io/badge/Platform-Windows-ff4d5f?style=flat-square&logo=windows&logoColor=white)
![License](https://img.shields.io/badge/License-GPL--v3-ff4d5f?style=flat-square)
![Status](https://img.shields.io/badge/Status-Active%20Development-orange?style=flat-square)

Professional network monitoring and visualization tool for Windows.

</div>

---

## What is NetLens?

NetLens is a network monitoring tool that combines the power of nmap with a clean, modern UI. It is built for security researchers and network administrators who need fast, detailed visibility into their infrastructure.

No bloat. No BS. Just raw network intelligence.

Designed and tested for Windows 10/11.

---

## Features

- **Windows Launcher**: double-click `run.bat`, confirm UAC, and the GUI opens — no manual setup
- **Continuous Monitoring**: lightweight agent that passively watches ARP and mDNS traffic without rescanning the whole network
- **Alerting**: real-time notification when a new, unauthorized device appears on the network
- **Continuous SNMP Polling**: periodic SNMP queries keep device status up to date between scan cycles
- **ARP Network Scan**: fast host discovery with local IEEE OUI database lookup
- **Range Cartography**: scan any IP / CIDR / range; routed ranges are mapped via traceroute (hosts grouped under their last hop router)
- **Interface Selection**: choose the actual adapter to scan on — the selected interface is passed to Scapy, so a disconnected adapter never silently eats the scan
- **Automatic Subnet Detection**: prefers the default-route interface and skips loopback, link-local and disconnected adapters
- **Hostname Resolution**: reverse DNS, NetBIOS and mDNS detection
- **Device Fingerprinting**: TTL-based OS hint, TCP port probing on topology-relevant ports, raw SNMP `sysDescr` query
- **Embedded Service Fingerprinting**: passively detects iLO / InfoPrint / XPort / SATO / Zebra via banner grabbing and flags devices known to ship with default credentials
- **Role Detection**: automatic classification of each host — gateway, router, access point, switch, PC, Apple, mobile, Raspberry Pi, virtual machine, unknown — combining vendor, hostname, TTL, open ports and SNMP response
- **Real Network Topology Graph**: hierarchical vis.js graph reflecting the actual network structure: gateway at the top, intermediate devices on a second tier, clients grouped below their parent; toggle between Hierarchical and Force Atlas layouts
- **Subnet Bounding Boxes**: each detected subnet is drawn as a dashed overlay labeled with its CIDR
- **Typed Edges**: three visually distinct link types — uplink, backbone, client link
- **Topology Panel**: live overlay showing subnet, gateway IP, total devices and intermediate device count
- **Full nmap Integration**: SYN scan, UDP, OS detection, service version, NSE scripts
- **Banner Grabbing**: HTTP, SMB, FTP, SSH, SSL enumeration
- **Vulnerability Detection**: CVE lookup via vulners, vuln and malware scripts
- **Attack Surface**: exposed services, open ports and CVE overview per host with CVSS scoring and direct NVD link; exportable as CSV
- **Traffic Analyzer**: real-time packet capture with per-device stats, protocol coloring, filter bar, double-click to port scan; exportable as CSV
- **Traceroute**: ICMP based with real-time output
- **Live Monitoring**: auto-refresh the network graph at configurable intervals (30s / 60s / 120s)
- **Scan Export**: save full nmap output to `.txt`
- **Graph Export**: export the network topology as CSV or PNG
- **Custom Node Labels**: assign custom names to any device directly on the graph (double-click)
- **Light & Dark Themes**: switch instantly with `Ctrl+D` or from Settings; the topology graph follows the active palette
- **Russian / English Interface**: language follows Windows on first run and can be changed in Settings
- **Persistent Settings**: theme, language, interface, subnet, intervals and window geometry survive restarts
- **Modern Qt UI**: built with PyQt6, compact mode, toast notifications and keyboard shortcuts

---

## Requirements

- Windows 10/11
- Python 3.11+
- Nmap for Windows (official installer from nmap.org, includes Npcap)
- Npcap installed in "WinPcap API-compatible" mode (required for packet capture)
- Administrator privileges (required for ARP scanning and packet capture)

The repository ships with a ready-to-use `venv`, so no dependency installation is needed for a normal launch.

---

## Installation and launch

The simplest way — just double-click:

1. Double-click `run.bat`
2. Confirm the UAC prompt
3. The NetLens GUI opens

That's it. `run.bat` elevates itself, sets up the Nmap path and starts the GUI from the bundled virtual environment.

To refresh dependencies manually:

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

---

## Usage

### GUI

Double-click `run.bat` and confirm UAC.

On the first launch a small welcome dialog lets you pick the language and theme before you start; your choices are saved automatically.

### Keyboard shortcuts

| Shortcut | Action |
| --- | --- |
| `F5` | Scan the current subnet / target |
| `Ctrl+,` | Open Settings |
| `Ctrl+D` | Toggle light / dark theme |
| `Ctrl+1` … `Ctrl+4` | Switch between Home, Graph, Attack Surface and Traffic Analyzer |

### Settings

Open **Settings** from the toolbar or with `Ctrl+,`. The dialog has five tabs: **Appearance** (theme, font size, density), **Network** (interface, default subnet, live interval, scan timeout), **Behavior** (auto-scan, notifications, export folder), **Language** and **About**.

Settings are stored in `%APPDATA%\NetLens\settings.json`. To reset everything to defaults, delete that file and relaunch NetLens.

### Command line

```powershell
venv\Scripts\python.exe __main__.py                        # GUI
venv\Scripts\python.exe __main__.py scan                   # scan local subnet
venv\Scripts\python.exe __main__.py scan -t 192.168.1.0/24 # scan specific subnet
venv\Scripts\python.exe __main__.py scan -o json           # JSON output
venv\Scripts\python.exe __main__.py scan -o csv -f out.csv # save CSV
```

### Workflow

1. Select the network interface from the toolbar dropdown
2. Press **[ SCAN ]** to discover devices: each host is fingerprinted via TTL, port probing and SNMP
3. Click a device to see details and run quick actions (ping, traceroute, port scan)
4. Switch to **Graph** to explore the topology: hover nodes for full device info, double-click to assign a custom label
5. Toggle between **[ HIERARCHICAL ]** and **[ FORCE ATLAS ]** layout from the graph view
6. Use **Attack Surface** to run a deep nmap + vulners scan on any host and review CVEs
7. Use **Traffic Analyzer** to capture live packets, filter by device or protocol, and export to CSV
8. Enable **[ LIVE ]** in the graph view to keep the topology updated automatically
9. Enable **Continuous Monitoring** to passively listen on ARP/mDNS and get alerts on new devices without restarting a full scan

---

## Legal Disclaimer

This tool is designed for **authorized network auditing only**. Only use NetLens on networks you own or have explicit permission to test. Unauthorized scanning is illegal.

---

## Author

**jermiDEV**

---

## License

GPL-3.0-or-later. See [LICENSE](LICENSE).
