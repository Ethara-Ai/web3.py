from typing import (
    TYPE_CHECKING,
    Any,
    Callable,
)

from eth_utils.curried import (
    apply_formatter_at_index,
    apply_formatter_if,
    apply_formatters_to_dict,
    is_null,
    is_string,
)
from eth_utils.toolz import (
    complement,
    compose,
    curry,
    dissoc,
)
from hexbytes import (
    HexBytes,
)

from web3._utils.formatters import (
    hex_to_integer,
)
from web3._utils.rpc_abi import (
    RPC,
)
from web3.exceptions import (
    ExtraDataLengthError,
    Web3ValidationError,
)
from web3.middleware.formatting import (
    FormattingMiddlewareBuilder,
)
from web3.types import (
    Formatters,
    FormattersDict,
    RPCEndpoint,
    TxParams,
)

if TYPE_CHECKING:
    from web3 import (  # noqa: F401
        AsyncWeb3,
        Web3,
    )

MAX_EXTRADATA_LENGTH = 32

is_not_null = complement(is_null)
to_integer_if_hex = apply_formatter_if(is_string, hex_to_integer)


@curry
def _validate_chain_id(web3_chain_id: int, chain_id: int) -> int:
    pass


def _check_extradata_length(val: Any) -> Any:
    pass


def _transaction_normalizer(transaction: TxParams) -> TxParams:
    pass


def _transaction_param_validator(web3_chain_id: int) -> Callable[..., Any]:
    pass


BLOCK_VALIDATORS = {
    "extraData": _check_extradata_length,
}
block_validator = apply_formatter_if(
    is_not_null, apply_formatters_to_dict(BLOCK_VALIDATORS)
)

METHODS_TO_VALIDATE = [
    RPC.eth_sendTransaction,
    RPC.eth_estimateGas,
    RPC.eth_call,
    RPC.eth_createAccessList,
]


def _chain_id_validator(web3_chain_id: int) -> Callable[..., Any]:
    pass


def _build_formatters_dict(
    request_formatters: dict[RPCEndpoint, Any],
) -> FormattersDict:
    pass


# -- sync -- #


def build_method_validators(w3: "Web3", method: RPCEndpoint) -> FormattersDict:
    pass


# -- async --- #


async def async_build_method_validators(
    async_w3: "AsyncWeb3[Any]", method: RPCEndpoint
) -> FormattersDict:
    pass


ValidationMiddleware = FormattingMiddlewareBuilder.build(
    sync_formatters_builder=build_method_validators,
    async_formatters_builder=async_build_method_validators,
)
