from eth_typing import (
    HexStr,
)
from eth_utils import (
    to_bytes,
    to_hex,
)

from web3.exceptions import (
    Web3ValueError,
)


def to_hex_if_bytes(val: HexStr | str | bytes | bytearray) -> HexStr:
    """
    Note: This method does not validate against all cases and is only
    meant to work with bytes and hex strings.
    """
    pass


def to_bytes_if_hex(val: HexStr | str | bytes | bytearray) -> bytes:
    """
    Note: This method does not validate against all cases and is only
    meant to work with bytes and hex strings.
    """
    pass
