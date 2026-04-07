import itertools
import logging
from typing import (
    Any,
    Callable,
    NoReturn,
)

from eth_typing import (
    ABI,
    ABIFunction,
    HexStr,
    TypeStr,
)
from eth_utils import (
    abi_to_signature,
    filter_abi_by_type,
    function_abi_to_4byte_selector,
    is_0x_prefixed,
    is_binary_address,
    is_boolean,
    is_bytes,
    is_checksum_address,
    is_dict,
    is_hex_address,
    is_integer,
    is_list_like,
    is_string,
)
from eth_utils.curried import (
    apply_formatter_to_array,
)
from eth_utils.hexadecimal import (
    encode_hex,
)
from eth_utils.toolz import (
    compose,
    groupby,
    valfilter,
    valmap,
)

from ens.utils import (
    is_valid_ens_name,
)
from web3._utils.abi import (
    is_address_type,
    is_array_type,
    is_bool_type,
    is_bytes_type,
    is_int_type,
    is_recognized_type,
    is_string_type,
    is_uint_type,
    length_of_array_type,
    sub_type_of_array_type,
)
from web3._utils.formatters import (
    apply_error_formatters,
)
from web3.exceptions import (
    BadResponseFormat,
    InvalidAddress,
    MethodUnavailable,
    RequestTimedOut,
    TransactionNotFound,
    Web3RPCError,
    Web3TypeError,
    Web3ValueError,
)
from web3.types import (
    RPCResponse,
)


def _prepare_selector_collision_msg(duplicates: dict[HexStr, ABIFunction]) -> str:
    pass


def validate_abi(abi: ABI) -> None:
    """
    Helper function for validating an ABI
    """
    pass


def validate_abi_type(abi_type: TypeStr) -> None:
    """
    Helper function for validating an abi_type
    """
    pass


def validate_abi_value(abi_type: TypeStr, value: Any) -> None:
    """
    Helper function for validating a value against the expected abi_type
    Note: abi_type 'bytes' must either be python3 'bytes' object or ''
    """
    pass


def is_not_address_string(value: Any) -> bool:
    pass


def validate_address(value: Any) -> None:
    """
    Helper function for validating an address
    """
    pass


def has_one_val(*args: Any, **kwargs: Any) -> bool:
    pass


def assert_one_val(*args: Any, **kwargs: Any) -> None:
    pass


# -- RPC Response Validation -- #

KNOWN_REQUEST_TIMEOUT_MESSAGING = {
    # Note: It's important to be very explicit here and not too broad. We don't want
    # to accidentally catch a message that is not for a request timeout. In the worst
    # case, we raise something more generic like `Web3RPCError`. JSON-RPC unfortunately
    # has not standardized error codes for request timeouts.
    "request timed out",  # go-ethereum
}
METHOD_NOT_FOUND = -32601


def _validate_subscription_fields(response: RPCResponse) -> None:
    pass


def _raise_bad_response_format(response: RPCResponse, error: str = "") -> None:
    pass


def raise_error_for_batch_response(
    response: RPCResponse,
    logger: logging.Logger | None = None,
) -> NoReturn:
    pass


def validate_rpc_response_and_raise_if_error(
    response: RPCResponse,
    error_formatters: Callable[..., Any] | None,
    is_subscription_response: bool = False,
    logger: logging.Logger | None = None,
    params: Any | None = None,
) -> None:
    pass
