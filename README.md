# Day 1 — IPv4 Subnet Calculator

Part of my **DEVNET Associate learning journey**: one small network-automation
project every day, built with Python.

## What it does
Give it an IP address with a CIDR prefix and it prints the network address,
broadcast address, netmask, wildcard mask, usable host count and host range.

## Run
```bash
python subnet_calculator.py 192.168.1.10/24
```

## Example output
```
Network           : 192.168.1.0
Broadcast         : 192.168.1.255
Netmask           : 255.255.255.0
Wildcard          : 0.0.0.255
Prefix            : 24
Total Addresses   : 256
Usable Hosts      : 254
First Host        : 192.168.1.1
Last Host         : 192.168.1.254
Is Private        : True
```

## Tests
```bash
python -m pytest test_subnet_calculator.py
```

## What I learned
- Python's built-in `ipaddress` module for IPv4 network calculations
- CIDR notation, netmask vs wildcard mask
- Writing simple unit tests with pytest
