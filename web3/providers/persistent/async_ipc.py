import asyncio
import errno
import json
import logging
from pathlib import (
    Path,
)
import sys
from typing import (
    Any,
)

from web3.types import (
    RPCEndpoint,
    RPCResponse,
)

from . import (
    PersistentConnectionProvider,
)
from ...exceptions import (
    PersistentConnectionClosedOK,
    ProviderConnectionError,
    ReadBufferLimitReached,
    Web3TypeError,
)
from ..ipc import (
    get_default_ipc_path,
)


async def async_get_ipc_socket(
    ipc_path: str, read_buffer_limit: int
) -> tuple[asyncio.StreamReader, asyncio.StreamWriter]:
    pass


class AsyncIPCProvider(PersistentConnectionProvider):
    logger = logging.getLogger("web3.providers.AsyncIPCProvider")

    _reader: asyncio.StreamReader | None = None
    _writer: asyncio.StreamWriter | None = None
    _decoder: json.JSONDecoder = json.JSONDecoder()

    def __init__(
        self,
        ipc_path: str | Path | None = None,
        read_buffer_limit: int = 20 * 1024 * 1024,  # 20 MB
        # `PersistentConnectionProvider` kwargs can be passed through
        **kwargs: Any,
    ) -> None:
        # initialize the ipc_path before calling the super constructor
        if ipc_path is None:
            self.ipc_path = get_default_ipc_path()
        elif isinstance(ipc_path, str) or isinstance(ipc_path, Path):
            self.ipc_path = str(Path(ipc_path).expanduser().resolve())
        else:
            raise Web3TypeError("ipc_path must be of type string or pathlib.Path")
        super().__init__(**kwargs)
        self.read_buffer_limit = read_buffer_limit

    def __str__(self) -> str:
        return f"<{self.__class__.__name__} {self.ipc_path}>"

    async def is_connected(self, show_traceback: bool = False) -> bool:
        pass

    async def socket_send(self, request_data: bytes) -> None:
        pass

    async def socket_recv(self) -> RPCResponse:
        pass

    # -- private methods -- #

    async def _socket_send(self, request_data: bytes) -> None:
        pass

    async def _reset_socket(self) -> None:
        pass

    async def _provider_specific_connect(self) -> None:
        pass

    async def _provider_specific_disconnect(self) -> None:
        # this should remain idempotent
        pass

    async def _provider_specific_socket_reader(self) -> RPCResponse:
        pass

    def _error_log_listener_task_exception(self, e: Exception) -> None:
        pass
