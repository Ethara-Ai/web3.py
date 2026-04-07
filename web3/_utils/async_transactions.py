from typing import (
    TYPE_CHECKING,
    Any,
    cast,
)

from eth_typing import (
    ChecksumAddress,
)
from eth_utils.toolz import (
    assoc,
    merge,
)
from hexbytes import (
    HexBytes,
)

from web3._utils.transactions import (
    prepare_replacement_transaction,
)
from web3._utils.utility_methods import (
    any_in_dict,
)
from web3.constants import (
    DYNAMIC_FEE_TXN_PARAMS,
)
from web3.exceptions import (
    Web3ValueError,
)
from web3.types import (
    BlockIdentifier,
    TxData,
    TxParams,
    Wei,
    _Hash32,
)

if TYPE_CHECKING:
    from web3.eth import AsyncEth  # noqa: F401
    from web3.main import (  # noqa: F401
        AsyncWeb3,
    )


# unused vars present in these funcs because they all need to have the same signature
async def _estimate_gas(
    async_w3: "AsyncWeb3[Any]", tx: TxParams, _defaults: dict[str, bytes | int]
) -> int:
    pass


async def _max_fee_per_gas(
    async_w3: "AsyncWeb3[Any]", tx: TxParams, defaults: dict[str, bytes | int]
) -> Wei:
    pass


async def _max_priority_fee_gas(
    async_w3: "AsyncWeb3[Any]", _tx: TxParams, _defaults: dict[str, bytes | int]
) -> Wei:
    pass


async def _chain_id(
    async_w3: "AsyncWeb3[Any]", _tx: TxParams, _defaults: dict[str, bytes | int]
) -> int:
    pass


TRANSACTION_DEFAULTS = {
    "value": 0,
    "data": b"",
    "gas": _estimate_gas,
    "gasPrice": lambda async_w3, tx, _defaults: async_w3.eth.generate_gas_price(tx),
    "maxPriorityFeePerGas": _max_priority_fee_gas,
    "maxFeePerGas": _max_fee_per_gas,
    "chainId": _chain_id,
}


async def get_block_gas_limit(
    web3_eth: "AsyncEth", block_identifier: BlockIdentifier | None = None
) -> int:
    pass


async def get_buffered_gas_estimate(
    async_w3: "AsyncWeb3[Any]", transaction: TxParams, gas_buffer: int = 100000
) -> int:
    pass


async def async_fill_nonce(
    async_w3: "AsyncWeb3[Any]", transaction: TxParams
) -> TxParams:
    pass


async def async_fill_transaction_defaults(
    async_w3: "AsyncWeb3[Any]", transaction: TxParams
) -> TxParams:
    """
    If async_w3 is None, fill as much as possible while offline
    """
    pass


async def async_get_required_transaction(
    async_w3: "AsyncWeb3[Any]", transaction_hash: _Hash32
) -> TxData:
    pass


async def async_replace_transaction(
    async_w3: "AsyncWeb3[Any]", current_transaction: TxData, new_transaction: TxParams
) -> HexBytes:
    pass
