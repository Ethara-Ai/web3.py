import math
from typing import (
    TYPE_CHECKING,
    Any,
    Literal,
    Union,
    cast,
)

from eth_typing import (
    ChecksumAddress,
)
from eth_utils.toolz import (
    assoc,
    curry,
    merge,
)
from hexbytes import (
    HexBytes,
)

from web3._utils.utility_methods import (
    all_in_dict,
    any_in_dict,
)
from web3.constants import (
    DYNAMIC_FEE_TXN_PARAMS,
)
from web3.exceptions import (
    Web3AttributeError,
    Web3ValueError,
)
from web3.types import (
    BlockIdentifier,
    TxData,
    TxParams,
    _Hash32,
)

TX_PARAM_LITERALS = Literal[
    "type",
    "from",
    "to",
    "gas",
    "maxFeePerGas",
    "maxPriorityFeePerGas",
    "gasPrice",
    "value",
    "data",
    "nonce",
    "chainId",
    "accessList",
    "maxFeePerBlobGas",
    "blobVersionedHashes",
]

VALID_TRANSACTION_PARAMS: list[TX_PARAM_LITERALS] = [
    "type",
    "from",
    "to",
    "gas",
    "accessList",
    "maxFeePerGas",
    "maxPriorityFeePerGas",
    "gasPrice",
    "value",
    "data",
    "nonce",
    "chainId",
    "maxFeePerBlobGas",
    "blobVersionedHashes",
]

TRANSACTION_DEFAULTS = {
    "value": 0,
    "data": b"",
    "gas": lambda w3, tx, _defaults: w3.eth.estimate_gas(tx),
    "gasPrice": lambda w3, tx, _defaults: w3.eth.generate_gas_price(tx),
    "maxPriorityFeePerGas": lambda w3, _tx, _defaults: w3.eth.max_priority_fee,
    "maxFeePerGas": (
        lambda w3, tx, defaults: (
            tx.get("maxPriorityFeePerGas", defaults.get("maxPriorityFeePerGas"))
            + (2 * w3.eth.get_block("latest")["baseFeePerGas"])
        )
    ),
    "chainId": lambda w3, _tx, _defaults: w3.eth.chain_id,
}

if TYPE_CHECKING:
    from web3 import (  # noqa: F401
        AsyncWeb3,
        Web3,
    )


@curry
def fill_nonce(w3: "Web3", transaction: TxParams) -> TxParams:
    pass


@curry
def fill_transaction_defaults(w3: "Web3", transaction: TxParams) -> TxParams:
    """
    If w3 is None, fill as much as possible while offline
    """
    pass


def get_block_gas_limit(
    w3: "Web3", block_identifier: BlockIdentifier | None = None
) -> int:
    pass


def get_buffered_gas_estimate(
    w3: "Web3", transaction: TxParams, gas_buffer: int = 100000
) -> int:
    pass


def get_required_transaction(w3: "Web3", transaction_hash: _Hash32) -> TxData:
    pass


def extract_valid_transaction_params(transaction_params: TxData) -> TxParams:
    pass


def assert_valid_transaction_params(transaction_params: TxParams) -> None:
    pass


def prepare_replacement_transaction(
    w3: Union["Web3", "AsyncWeb3[Any]"],
    original_transaction: TxData,
    replacement_transaction: TxParams,
    gas_multiplier: float = 1.125,
) -> TxParams:
    pass


def replace_transaction(
    w3: "Web3", current_transaction: TxData, new_transaction: TxParams
) -> HexBytes:
    pass
