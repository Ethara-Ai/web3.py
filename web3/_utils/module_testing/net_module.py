import pytest
from typing import (
    TYPE_CHECKING,
    Any,
)

from eth_utils import (
    is_boolean,
    is_integer,
    is_string,
)

if TYPE_CHECKING:
    from web3 import (  # noqa: F401
        AsyncWeb3,
        Web3,
    )


class NetModuleTest:
    def test_net_version(self, w3: "Web3") -> None:
        pass

    def test_net_listening(self, w3: "Web3") -> None:
        pass

    def test_net_peer_count(self, w3: "Web3") -> None:
        pass


class AsyncNetModuleTest:
    @pytest.mark.asyncio
    async def test_net_version(self, async_w3: "AsyncWeb3[Any]") -> None:
        pass

    @pytest.mark.asyncio
    async def test_net_listening(self, async_w3: "AsyncWeb3[Any]") -> None:
        pass

    @pytest.mark.asyncio
    async def test_net_peer_count(self, async_w3: "AsyncWeb3[Any]") -> None:
        pass
