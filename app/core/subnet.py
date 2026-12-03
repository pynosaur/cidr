#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Author: @spacemany2k38
# 2026-12-03

"""Subnet arithmetic for IPv4 and IPv6 CIDR blocks."""

import ipaddress
from typing import List, Tuple


def describe(text: str) -> List[Tuple[str, str]]:
    """Facts about a CIDR block, as (label, value) rows.

    A bare address is a block of one: /32 for IPv4, /128 for IPv6.
    """
    try:
        interface = ipaddress.ip_interface(text.strip())
    except ValueError:
        raise ValueError(
            f"'{text}' is not a valid address or CIDR block"
        ) from None

    network = interface.network
    size = network.num_addresses
    first, last, hosts = network[0], network[-1], size

    # IPv4 reserves the first and last address of a block, except in
    # /31 point-to-point links (RFC 3021) and /32 single hosts.
    classic_ipv4 = network.version == 4 and network.prefixlen <= 30
    if classic_ipv4:
        first, last, hosts = network[1], network[-2], size - 2

    rows = [
        ("address", str(interface.ip)),
        ("network", str(network)),
        ("netmask", str(network.netmask)),
        ("wildcard", str(network.hostmask)),
    ]
    if network.version == 4:
        rows.append(("broadcast", str(network.broadcast_address)))
    rows += [
        ("first host", str(first)),
        ("last host", str(last)),
        ("hosts", str(hosts)),
        ("version", f"IPv{network.version}"),
    ]
    return rows


def contains(block: str, address: str) -> bool:
    """True when the address falls inside the CIDR block."""
    try:
        network = ipaddress.ip_network(block.strip(), strict=False)
    except ValueError:
        raise ValueError(f"'{block}' is not a valid CIDR block") from None
    try:
        candidate = ipaddress.ip_address(address.strip())
    except ValueError:
        raise ValueError(f"'{address}' is not a valid address") from None
    return candidate in network
