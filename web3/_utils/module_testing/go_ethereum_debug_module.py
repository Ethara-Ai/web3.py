import pytest
from typing import (
    Any,
    cast,
)

from eth_typing import (
    HexStr,
)

from web3 import (
    AsyncWeb3,
    Web3,
)
from web3.types import (
    BlockData,
    CallTrace,
    ChecksumAddress,
    DiffModeTrace,
    OpcodeTrace,
    PrestateTrace,
)


class GoEthereumAsyncDebugModuleTest:
    @pytest.mark.asyncio
    async def test_async_geth_debug_trace_transaction_opcode_logger(
        self, async_w3: "AsyncWeb3[Any]", txn_hash_with_log: HexStr
    ) -> None:
        pass

    @pytest.mark.asyncio
    async def test_async_geth_debug_trace_transaction_call_tracer(
        self, async_w3: "AsyncWeb3[Any]", txn_hash_with_log: HexStr
    ) -> None:
        pass

    @pytest.mark.asyncio
    async def test_async_geth_debug_trace_transaction_prestate_tracer_diffMode(
        self, async_w3: "AsyncWeb3[Any]", txn_hash_with_log: HexStr
    ) -> None:
        pass

    @pytest.mark.asyncio
    async def test_async_geth_debug_trace_transaction_prestate_tracer(
        self,
        async_w3: "AsyncWeb3[Any]",
        txn_hash_with_log: HexStr,
        async_block_with_txn_with_log: BlockData,
    ) -> None:
        pass


class GoEthereumDebugModuleTest:
    def test_geth_debug_trace_transaction_opcode_logger(
        self, w3: "Web3", txn_hash_with_log: HexStr
    ) -> None:
        pass

    def test_geth_debug_trace_transaction_call_tracer(
        self, w3: "Web3", txn_hash_with_log: HexStr
    ) -> None:
        pass

    def test_geth_debug_trace_transaction_prestate_tracer_diffmode(
        self, w3: "Web3", txn_hash_with_log: HexStr
    ) -> None:
        pass

    def test_geth_debug_trace_transaction_prestate_tracer(
        self, w3: "Web3", txn_hash_with_log: HexStr
    ) -> None:
        pass
