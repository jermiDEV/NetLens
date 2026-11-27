<div align="center">

<img src="ui/assets/logosite.png" alt="NetLens" width="420">

# NetLens

**Nmap was blind. NetLens sees.**

![Python](https://img.shields.io/badge/Python-3.11%2B-ff4d5f?style=flat-square&logo=python&logoColor=white)
![Windows](https://img.shields.io/badge/Windows-10%2F11-ff4d5f?style=flat-square&logo=windows&logoColor=white)
![Version](https://img.shields.io/badge/version-1.0.2-ff4d5f?style=flat-square)
![License](https://img.shields.io/badge/license-GPL--3.0-ff4d5f?style=flat-square)
![Stack](https://img.shields.io/badge/stack-PyQt6%20%7C%20Scapy%20%7C%20Nmap-20232e?style=flat-square)

[Русский](README.md) · **English**

</div>

![NetLens dashboard showing hosts, roles and quick actions](docs/screenshots/dashboard-dark.png)

> **NetLens** is a Windows desktop network analyzer that turns raw `nmap` output into an operational picture: what is on the network, what role each host plays, what is exposed, where the weak spots are and how everything is connected.
>
> It is not just another scanner. It is the situational-awareness layer between low-level packet work and a real decision by an administrator or researcher.

---

## Why it exists

Real networks rarely match the diagram in the documentation. Shadow devices, forgotten management interfaces, stale services and default credentials show up over time. `nmap` gives you ports, but not the answers that matter:

- what the device is and which role it plays;
- which router/switch it sits behind;
- whether known vulnerabilities are present and how severe they are;
- whether anything new appeared since the last audit.

NetLens answers those questions in one window. Core analysis runs locally on the operator's machine — no central dashboard, no external agent.

**Typical uses:**

| Scenario | What NetLens gives you |
| --- | --- |
| LAN inventory | Fast host map with MAC, vendor, hostname, TTL OS hint and role |
| Perimeter audit | Open ports, service versions, CVEs with CVSS and direct NVD links |
| Incident response | New-device alerts via ARP/mDNS and live traffic analysis |
| Segmentation checks | Topology graph with subnets, gateways and intermediate hops |
| Documentation | PNG/CSV topology export and full scan output to TXT |
| Lab and training | A visual view of what a scanner actually sees |

> ⚠️ **Authorized networks only.** NetLens is built for networks you own or have explicit permission to test. Scanning third-party networks is illegal.

---

## Features

### Discovery and mapping

- **ARP scanning** with a local IEEE OUI database — fast subnet discovery without extra noise.
- **Interface selection** — scans the adapter you pick; virtual or disconnected adapters cannot silently swallow the request.
- **Automatic subnet detection** — prefers the default-route interface and skips loopback, link-local and disconnected adapters.
- **Ranges and CIDRs** — arbitrary IP / CIDR / range, with routed ranges mapped through traceroute.
- **Fingerprinting** — reverse DNS, NetBIOS, mDNS, TTL-based OS hints, targeted TCP probes and SNMP `sysDescr`.
- **Role detection** — gateway, router, access point, switch, PC, Apple, mobile, Raspberry Pi, VM, unknown.
- **Passive signatures** — iLO / InfoPrint / XPort / SATO / Zebra banner detection and default-credential warnings.

### Topology

- **Hierarchical vis.js graph**: gateway on top, intermediate devices below, clients grouped under their parent.
- **Force Atlas** layout as an alternative.
- **Subnet bounding boxes** with CIDR labels and three edge types: uplink, backbone, client.
- **Custom node labels** via double-click.
- **PNG / CSV export** and a **live mode** with 30/60/120 s refresh.

### Deep analysis

- **Full nmap integration**: SYN, UDP, OS detection, service versions, NSE scripts.
- **Banner grabbing** for HTTP, SMB, FTP, SSH and SSL.
- **Attack surface view**: ports, services, `vulners` / `vuln` CVEs, CVSS scoring, NVD links and CSV export.
- **Traffic analyzer**: live packet capture, per-device statistics, protocol colors, filters and double-click port scan.
- **Traceroute** with real-time output.
- **Continuous monitoring**: passive ARP/mDNS listening with alerts for newly appearing devices.

### Day-to-day comfort

- **Light and dark themes** with instant `Ctrl+D` toggle; the graph follows the active palette.
- **Russian / English UI** — language follows Windows on first run and can be changed in Settings.
- **Persistent settings** in `%APPDATA%\NetLens\settings.json`.
- **Compact mode**, toast notifications and keyboard shortcuts.

---

## Quick start

### Requirements

- Windows 10/11
- Python 3.11+ (only to rebuild the environment)
- [Nmap for Windows](https://nmap.org/download.html) with Npcap
- Npcap in **WinPcap API-compatible** mode for packet capture
- Administrator privileges for ARP scanning and capture

A working `venv` is included, so a normal launch needs a single action.

### Launch

1. Double-click `run.bat`.
2. Confirm the UAC prompt.
3. On first run pick language and theme — the choice is remembered.
4. Select a **physical network adapter** with a gateway in the toolbar and press **[ SCAN ]**.

`run.bat` elevates itself, sets the Nmap path and starts the GUI from `venv`.

To rebuild the environment:

```powershell
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
```

### Command line

```powershell
venv\Scripts\python.exe __main__.py                        # GUI
venv\Scripts\python.exe __main__.py scan                   # local subnet
venv\Scripts\python.exe __main__.py scan -t 192.168.1.0/24 # specific subnet
venv\Scripts\python.exe __main__.py scan -o json           # JSON output
venv\Scripts\python.exe __main__.py scan -o csv -f out.csv # CSV file
```

---

## Workflow

1. Pick the network interface in the toolbar.
2. Press **[ SCAN ]** — hosts are fingerprinted via TTL, TCP probes and SNMP.
3. Click a device for details and quick actions: ping, traceroute, port scan.
4. Open **Graph** to explore hierarchy, subnets and links.
5. Switch between **[ HIERARCHICAL ]** and **[ FORCE ATLAS ]**.
6. Use **Attack Surface** for a deep `nmap + vulners` run on a host.
7. Use **Traffic Analyzer** to capture, filter and export packets.
8. Enable **[ LIVE ]** for automatic topology refresh.
9. Enable **Continuous Monitoring** to catch new devices without a full rescan.

> Note: the graph is empty until the first **[ SCAN ]** — that is expected.

---

## Screenshots

<p align="center"><b>Network topology · dark theme</b></p>
<p align="center"><img src="docs/screenshots/topology-dark.png" alt="NetLens topology graph in dark theme" width="760"></p>

<p align="center"><b>Attack surface</b></p>
<p align="center"><img src="docs/screenshots/attack-surface.png" alt="Vulnerability and open-port analysis tab" width="760"></p>

<p align="center"><b>Traffic analyzer · light theme</b></p>
<p align="center"><img src="docs/screenshots/traffic-analyzer.png" alt="Live traffic capture and per-device statistics" width="760"></p>

<p align="center"><b>Dashboard · light theme</b></p>
<p align="center"><img src="docs/screenshots/dashboard-light.png" alt="NetLens dashboard in light theme" width="760"></p>

---

## Interface

| Shortcut | Action |
| --- | --- |
| `F5` | Scan current subnet / target |
| `Ctrl+,` | Open Settings |
| `Ctrl+D` | Toggle light / dark theme |
| `Ctrl+1` … `Ctrl+4` | Home, Graph, Attack Surface, Traffic Analyzer |

Settings has five tabs: **Appearance**, **Network**, **Behavior**, **Language** and **About**. To reset everything, delete `%APPDATA%\NetLens\settings.json` and relaunch.

---

## Project structure

```text
NetLens/
├── __main__.py              # CLI and GUI entry point
├── run.bat                  # self-elevating Windows launcher
├── core/
│   ├── scanner.py           # ARP/Scapy discovery, SNMP, resolving
│   ├── settings.py          # persistent settings
│   ├── version.py           # single source of version
│   └── oui.csv              # local IEEE vendor database
├── ui/
│   ├── app.py               # MainWindow, workers, graph, tabs
│   ├── i18n.py              # RU/EN strings
│   ├── theme.py             # palettes and QSS
│   ├── settings_dialog.py   # settings and first-run dialog
│   └── assets/              # vis.js graph, logos
├── docs/screenshots/        # real UI captures
└── img/icons/               # sidebar icons
```

---

## Security and scope

- Authorized auditing only.
- Do not use virtual adapters (`Npcap LoopBack Adapter`, Radmin VPN, VMware/Hyper-V/TAP) for LAN scans — pick a physical interface with a gateway.
- Scan errors are surfaced in the UI instead of crashing the app; malformed nmap XML is handled safely.
- To report a vulnerability, see [SECURITY.md](SECURITY.md).

---

## Roadmap

- Packaged release with an installer and signature.
- Repository CI checks and worker tests.
- Unified PDF/HTML audit report export.
- Extended passive fingerprinting database.

---

## Contributing and license

Found a bug or have an idea? Open an issue using the template or send a PR — see [CONTRIBUTING.md](CONTRIBUTING.md). Changes are tracked in [CHANGELOG.md](CHANGELOG.md).

**GPL-3.0-or-later.** See [LICENSE](LICENSE).

**Author:** jermiDEV
