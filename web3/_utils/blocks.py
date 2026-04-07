from typing import (
    Any,
)

from eth_utils import (
    is_bytes,
    is_hex,
    is_integer,
    is_string,
    is_text,
    remove_0x_prefix,
)
from eth_utils.toolz import (
    curry,
)

from web3.exceptions import (
    Web3TypeError,
    Web3ValueError,
)
from web3.types import (
    RPCEndpoint,
)


def is_predefined_block_number(value: Any) -> bool:
    pass


def is_hex_encoded_block_hash(value: Any) -> bool:
    pass


def is_hex_encoded_block_number(value: Any) -> bool:
    pass


@curry
def select_method_for_block_identifier(
    value: Any, if_hash: RPCEndpoint, if_number: RPCEndpoint, if_predefined: RPCEndpoint
) -> RPCEndpoint | None:
    if is_predefined_block_number(value):
        return if_predefined
    elif isinstance(value, bytes):
        return if_hash
    elif is_hex_encoded_block_hash(value):
        return if_hash
    elif is_integer(value) and (0 <= value < 2**256):
        return if_number
    elif is_hex_encoded_block_number(value):
        return if_number
    else:
        raise Web3ValueError(
            f"Value did not match any of the recognized block identifiers: {value}"
        )
