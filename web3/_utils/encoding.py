# String encodings and numeric representations
import json
import re
from typing import (
    Any,
    Callable,
    Iterable,
    Sequence,
)

from eth_abi.encoding import (
    BaseArrayEncoder,
)
from eth_typing import (
    HexStr,
    Primitives,
    TypeStr,
)
from eth_utils import (
    add_0x_prefix,
    encode_hex,
    is_bytes,
    is_hex,
    is_list_like,
    remove_0x_prefix,
    to_bytes,
    to_hex,
)
from eth_utils.toolz import (
    curry,
)
from hexbytes import (
    HexBytes,
)
from pydantic import (
    BaseModel,
)

from web3._utils.abi import (
    is_address_type,
    is_array_type,
    is_bool_type,
    is_bytes_type,
    is_int_type,
    is_string_type,
    is_uint_type,
    size_of_type,
    sub_type_of_array_type,
)
from web3._utils.validation import (
    validate_abi_type,
    validate_abi_value,
)
from web3.datastructures import (
    AttributeDict,
)
from web3.exceptions import (
    Web3TypeError,
    Web3ValueError,
)


def hex_encode_abi_type(
    abi_type: TypeStr, value: Any, force_size: int | None = None
) -> HexStr:
    """
    Encodes value into a hex string in format of abi_type
    """
    pass


def to_hex_twos_compliment(value: Any, bit_size: int) -> HexStr:
    """
    Converts integer value to twos compliment hex representation with given bit_size
    """
    pass


def to_hex_with_size(value: Any, bit_size: int) -> HexStr:
    """
    Converts a value to hex with given bit_size:
    """
    pass


def pad_hex(value: Any, bit_size: int) -> HexStr:
    """
    Pads a hex string up to the given bit_size
    """
    pass


def trim_hex(hexstr: HexStr) -> HexStr:
    pass


@curry
def pad_bytes(fill_with: bytes, num_bytes: int, unpadded: bytes) -> bytes:
    return unpadded.rjust(num_bytes, fill_with)


zpad_bytes = pad_bytes(b"\0")


@curry
def text_if_str(
    to_type: Callable[..., str], text_or_primitive: Primitives | HexStr | str
) -> str:
    """
    Convert to a type, assuming that strings can be only unicode text (not a hexstr)

    @param to_type is a function that takes the arguments (primitive, hexstr=hexstr,
        text=text), eg~ to_bytes, to_text, to_hex, to_int, etc
    @param text_or_primitive in bytes, str, or int.
    """
    pass


@curry
def hexstr_if_str(
    to_type: Callable[..., HexStr], hexstr_or_primitive: Primitives | HexStr | str
) -> HexStr:
    """
    Convert to a type, assuming that strings can be only hexstr (not unicode text)

    @param to_type is a function that takes the arguments (primitive, hexstr=hexstr,
        text=text), eg~ to_bytes, to_text, to_hex, to_int, etc
    @param hexstr_or_primitive in bytes, str, or int.
    """
    pass


class FriendlyJsonSerde:
    """
    Friendly JSON serializer & deserializer

    When encoding or decoding fails, this class collects
    information on which fields failed, to show more
    helpful information in the raised error messages.
    """

    def _json_mapping_errors(self, mapping: dict[Any, Any]) -> Iterable[str]:
        pass

    def _json_list_errors(self, iterable: Iterable[Any]) -> Iterable[str]:
        pass

    def _friendly_json_encode(
        self, obj: dict[Any, Any], cls: type[json.JSONEncoder] | None = None
    ) -> str:
        pass

    def json_decode(self, json_str: str) -> dict[Any, Any]:
        pass

    def json_encode(
        self, obj: dict[Any, Any], cls: type[json.JSONEncoder] | None = None
    ) -> str:
        pass


def to_4byte_hex(hex_or_str_or_bytes: HexStr | str | bytes | int) -> HexStr:
    pass


class DynamicArrayPackedEncoder(BaseArrayEncoder):
    is_dynamic = True

    def encode(self, value: Sequence[Any]) -> bytes:
        pass


#  TODO: Replace with eth-abi packed encoder once web3 requires eth-abi>=2
def encode_single_packed(_type: TypeStr, value: Any) -> bytes:
    pass


class Web3JsonEncoder(json.JSONEncoder):
    def default(self, obj: Any) -> dict[Any, Any] | HexStr:
        pass


def to_json(obj: dict[Any, Any]) -> str:
    """
    Convert a complex object (like a transaction object) to a JSON string
    """
    pass
