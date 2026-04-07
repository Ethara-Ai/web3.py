import pytest
from typing import (
    Any,
)

from web3 import (
    AsyncWeb3,
    Web3,
)


class GoEthereumAsyncTxPoolModuleTest:
    @pytest.mark.asyncio
    async def test_async_geth_txpool_inspect(self, async_w3: "AsyncWeb3[Any]") -> None:
        pass

    @pytest.mark.asyncio
    async def test_async_geth_txpool_content(self, async_w3: "AsyncWeb3[Any]") -> None:
        pass

    @pytest.mark.asyncio
    async def test_async_geth_txpool_status(self, async_w3: "AsyncWeb3[Any]") -> None:
        pass


class GoEthereumTxPoolModuleTest:
    def test_geth_txpool_inspect(self, w3: "Web3") -> None:
        pass

    def test_geth_txpool_content(self, w3: "Web3") -> None:
        pass

    def test_geth_txpool_status(self, w3: "Web3") -> None:
        pass
