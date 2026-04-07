import codecs
import functools
import json
from typing import (
    TYPE_CHECKING,
    Any,
    Callable,
    cast,
)

from eth_abi.exceptions import (
    ParseError,
)
from eth_abi.grammar import (
    BasicType,
    parse,
)
from eth_typing import (
    ABI,
    ChecksumAddress,
    HexStr,
    TypeStr,
)
from eth_utils import (
    to_bytes,
    to_checksum_address,
    to_hex,
    to_text,
)
from eth_utils.address import (
    is_binary_address,
)
from eth_utils.toolz import (
    curry,
)
from hexbytes import (
    HexBytes,
)

from ens import (
    ENS,
    AsyncENS,
)
from web3._utils.encoding import (
    hexstr_if_str,
    text_if_str,
)
from web3._utils.ens import (
    StaticENS,
    async_validate_name_has_address,
    is_ens_name,
    validate_name_has_address,
)
from web3._utils.validation import (
    validate_abi,
    validate_address,
)
from web3.exceptions import (
    InvalidAddress,
    NameNotFound,
    Web3ValueError,
)

if TYPE_CHECKING:
    from web3 import (  # noqa: F401
        AsyncWeb3,
        Web3,
    )


def implicitly_identity(
    to_wrap: Callable[[TypeStr, Any], Any],
) -> Callable[[TypeStr, Any], tuple[TypeStr, Any]]:
    pass


#
# Return Normalizers
#


@implicitly_identity
def addresses_checksummed(
    type_str: TypeStr, data: Any
) -> tuple[TypeStr, ChecksumAddress]:
    pass


@implicitly_identity
def decode_abi_strings(type_str: TypeStr, data: Any) -> tuple[TypeStr, str]:
    pass


#
# Argument Normalizers
#


def parse_basic_type_str(
    old_normalizer: Callable[[BasicType, TypeStr, Any], tuple[TypeStr, Any]],
) -> Callable[[TypeStr, Any], tuple[TypeStr, Any]]:
    """
    Modifies a normalizer to automatically parse the incoming type string.  If
    that type string does not represent a basic type (i.e. non-tuple type) or is
    not parsable, the normalizer does nothing.
    """
    pass


@implicitly_identity
@parse_basic_type_str
def abi_bytes_to_hex(
    abi_type: BasicType, type_str: TypeStr, data: Any
) -> tuple[TypeStr, HexStr] | None:
    pass


@implicitly_identity
@parse_basic_type_str
def abi_int_to_hex(
    abi_type: BasicType, type_str: TypeStr, data: Any
) -> tuple[TypeStr, HexStr] | None:
    pass


@implicitly_identity
def abi_string_to_hex(type_str: TypeStr, data: Any) -> tuple[TypeStr, str] | None:
    pass


@implicitly_identity
def abi_string_to_text(type_str: TypeStr, data: Any) -> tuple[TypeStr, str] | None:
    pass


@implicitly_identity
@parse_basic_type_str
def abi_bytes_to_bytes(
    abi_type: BasicType, type_str: TypeStr, data: Any
) -> tuple[TypeStr, HexStr] | None:
    pass


@implicitly_identity
def abi_address_to_hex(
    type_str: TypeStr, data: Any
) -> tuple[TypeStr, ChecksumAddress] | None:
    pass


@curry
def abi_ens_resolver(
    w3: "Web3",
    type_str: TypeStr,
    val: Any,
) -> tuple[TypeStr, Any]:
    pass


BASE_RETURN_NORMALIZERS = [
    addresses_checksummed,
]


#
# Property Normalizers
#


def normalize_abi(abi: ABI | str) -> ABI:
    pass


def normalize_address(
    ens: ENS, address: ChecksumAddress | None
) -> ChecksumAddress | None:
    pass


def normalize_address_no_ens(
    address: ChecksumAddress | None,
) -> ChecksumAddress | None:
    pass


def normalize_bytecode(bytecode: bytes | None) -> HexBytes | None:
    pass


# --- async -- #


async def async_abi_ens_resolver(
    async_w3: "AsyncWeb3[Any]",
    type_str: TypeStr,
    val: Any,
) -> tuple[TypeStr, Any]:
    pass
