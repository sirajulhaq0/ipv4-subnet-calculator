"""Day 1 - IPv4 Subnet Calculator (DEVNET learning journey).

Usage:
    python subnet_calculator.py 192.168.1.10/24
"""
import ipaddress
import sys


def subnet_info(cidr: str) -> dict:
    network = ipaddress.IPv4Network(cidr, strict=False)
    hosts = list(network.hosts())
    return {
        "network": str(network.network_address),
        "broadcast": str(network.broadcast_address),
        "netmask": str(network.netmask),
        "wildcard": str(network.hostmask),
        "prefix": network.prefixlen,
        "total_addresses": network.num_addresses,
        "usable_hosts": max(network.num_addresses - 2, 0),
        "first_host": str(hosts[0]) if hosts else "-",
        "last_host": str(hosts[-1]) if hosts else "-",
        "is_private": network.is_private,
    }


def main() -> None:
    if len(sys.argv) != 2:
        print("Usage: python subnet_calculator.py <IP/CIDR>  e.g. 192.168.1.10/24")
        raise SystemExit(1)
    try:
        info = subnet_info(sys.argv[1])
    except ValueError as exc:
        print(f"Invalid input: {exc}")
        raise SystemExit(1)
    for key, value in info.items():
        print(f"{key.replace('_', ' ').title():<18}: {value}")


if __name__ == "__main__":
    main()
