import pytest
from typing import (
    TYPE_CHECKING,
    Any,
)

from web3.datastructures import (
    AttributeDict,
)
from web3.types import (
    EnodeURI,
)

if TYPE_CHECKING:
    from web3 import (  # noqa: F401
        AsyncWeb3,
        Web3,
    )


class GoEthereumAdminModuleTest:
    def test_add_peer(self, w3: "Web3") -> None:
        pass

    def test_admin_datadir(self, w3: "Web3", datadir: str) -> None:
        pass

    def test_admin_node_info(self, w3: "Web3") -> None:
        pass

    def test_admin_peers(self, w3: "Web3") -> None:
        pass

    def test_admin_start_stop_http(self, w3: "Web3") -> None:
        pass

    def test_admin_start_stop_ws(self, w3: "Web3") -> None:
        pass


class GoEthereumAsyncAdminModuleTest:
    @pytest.mark.asyncio
    async def test_async_datadir(self, async_w3: "AsyncWeb3[Any]") -> None:
        pass

    @pytest.mark.asyncio
    async def test_async_node_info(self, async_w3: "AsyncWeb3[Any]") -> None:
        pass

    @pytest.mark.asyncio
    async def test_async_nodes(self, async_w3: "AsyncWeb3[Any]") -> None:
        pass

    @pytest.mark.asyncio
    async def test_admin_peers(self, async_w3: "AsyncWeb3[Any]") -> None:
        pass

    @pytest.mark.asyncio
    async def test_admin_start_stop_http(self, async_w3: "AsyncWeb3[Any]") -> None:
        pass

    @pytest.mark.asyncio
    async def test_admin_start_stop_ws(self, async_w3: "AsyncWeb3[Any]") -> None:
        pass
