from core.scanner import (
    _default_route_iface_name,
    get_local_subnet,
    resolve_scapy_iface,
    scan_network,
)

name = _default_route_iface_name()
print("default-route iface:", name, flush=True)
print("scapy device:", resolve_scapy_iface(name), flush=True)

subnet = get_local_subnet(name)
print("subnet:", subnet, flush=True)

hosts = scan_network(subnet, name)
print("hosts found:", len(hosts), flush=True)
for h in hosts:
    print(" ", h["ip"], h["mac"], "|", h.get("hostname"), "|", h.get("vendor"), "|", h.get("role"), flush=True)
