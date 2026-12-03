# cidr

Subnet calculator for IPv4 and IPv6 CIDR blocks. Give it a block such as 192.168.1.0/24 and it prints the network, netmask, broadcast, usable host range and host count. Give it a block and an address and it tells you whether the address is inside. Pure Python, stdlib only.

Version: 0.1.0

## Install

```bash
pget install cidr
```

## Usage

```bash
cidr 192.168.1.0/24             # Describe a /24
cidr 10.20.30.40/255.255.0.0    # Netmask notation works too
cidr 10.1.2.3/8                 # Any address inside the block
cidr 2001:db8::/48              # IPv6
cidr 10.0.0.0/8 10.42.0.7       # Is the address inside? exit 0
cidr 10.0.0.0/8 192.168.0.1     # Outside: exit 1
```

## Options

```
-h, --help        Show help message
-v, --version     Show version information
```

## Output

A table of address, network, netmask, wildcard, broadcast (IPv4), first host, last host, hosts and version. The membership check prints one line. Exit code 0 on success or inside, 1 on outside, 2 on invalid input.

## Notes

- IPv4 host counts exclude the network and broadcast addresses.
- /31 (RFC 3021) and /32 blocks count every address as usable.
- IPv6 has no broadcast address; every address in the block counts.
- Born from pyng and sock: know the subnet before you knock on it.

## Tests

```bash
python -m unittest discover -s test -v
```
