import asyncio
import ipaddress
import socket
from typing import (
    Awaitable,
    Callable,
)
from urllib.parse import (
    urlparse,
)

from web3.exceptions import (
    Web3ValidationError,
)

CcipUrlValidator = Callable[[str], None]
AsyncCcipUrlValidator = Callable[[str], Awaitable[None]]

BLOCKED_IP_NETWORKS = [
    ipaddress.ip_network("127.0.0.0/8"),
    ipaddress.ip_network("10.0.0.0/8"),
    ipaddress.ip_network("172.16.0.0/12"),
    ipaddress.ip_network("192.168.0.0/16"),
    ipaddress.ip_network("169.254.0.0/16"),
    ipaddress.ip_network("0.0.0.0/8"),
    ipaddress.ip_network("::1/128"),
    ipaddress.ip_network("fe80::/10"),
    ipaddress.ip_network("fc00::/7"),
    ipaddress.ip_network("::/128"),
]


def validate_ccip_url_scheme(url: str, allow_http: bool = False) -> None:
    pass


def _check_ip_blocked(ip_str: str) -> bool:
    pass


def validate_ccip_url_host(url: str) -> None:
    pass


async def async_validate_ccip_url_host(url: str) -> None:
    pass
