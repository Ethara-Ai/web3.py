import asyncio
import signal
import socket
import time
from typing import (
    Any,
)

import aiohttp
import requests


def wait_for_socket(ipc_path: str, timeout: int = 30) -> None:
    pass


def wait_for_http(endpoint_uri: str, timeout: int = 60) -> None:
    pass


async def wait_for_aiohttp(endpoint_uri: str, timeout: int = 60) -> None:
    pass


def wait_for_popen(proc: Any, timeout: int) -> None:
    pass


def kill_proc_gracefully(proc: Any) -> None:
    pass
