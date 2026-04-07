import copy
import functools
from typing import (
    TYPE_CHECKING,
    Any,
    Callable,
    Sequence,
    Union,
    cast,
)

from eth_abi.codec import (
    ABICodec,
)
from eth_abi.registry import (
    registry as default_registry,
)
from eth_typing import (
    ABI,
    ABICallable,
    ABIConstructor,
    ABIElement,
    ABIEvent,
    ABIFallback,
    ABIFunction,
    ABIReceive,
    ChecksumAddress,
    HexStr,
    TypeStr,
)
from eth_utils import (
    add_0x_prefix,
    encode_hex,
    filter_abi_by_name,
    filter_abi_by_type,
    get_abi_input_types,
)
from eth_utils.toolz import (
    pipe,
)
from hexbytes import (
    HexBytes,
)

from web3._utils.abi import (
    filter_by_argument_name,
    get_abi_element_signature,
    get_name_from_abi_element_identifier,
    map_abi_data,
    named_tree,
)
from web3._utils.blocks import (
    is_hex_encoded_block_hash,
)
from web3._utils.encoding import (
    to_hex,
)
from web3._utils.method_formatters import (
    to_integer_if_hex,
)
from web3._utils.normalizers import (
    abi_address_to_hex,
    abi_bytes_to_bytes,
    abi_ens_resolver,
    abi_string_to_text,
)
from web3.exceptions import (
    BlockNumberOutOfRange,
    Web3TypeError,
    Web3ValidationError,
    Web3ValueError,
)
from web3.types import (
    ABIElementIdentifier,
    BlockIdentifier,
    BlockNumber,
    TContractEvent,
    TContractFn,
    TxParams,
)
from web3.utils.abi import (
    check_if_arguments_can_be_encoded,
    get_abi_element,
    get_abi_element_info,
)

if TYPE_CHECKING:
    from web3 import (  # noqa: F401
        AsyncWeb3,
        Web3,
    )


def find_matching_event_abi(
    abi: ABI,
    event_name: str | None = None,
    argument_names: Sequence[str] | None = None,
) -> ABIEvent:
    pass


def encode_abi(
    w3: Union["AsyncWeb3[Any]", "Web3"],
    abi: ABIElement,
    arguments: Sequence[Any],
    data: HexStr | None = None,
) -> HexStr:
    pass


def prepare_transaction(
    address: ChecksumAddress,
    w3: Union["AsyncWeb3[Any]", "Web3"],
    abi_element_identifier: ABIElementIdentifier,
    contract_abi: ABI | None = None,
    abi_callable: ABICallable | None = None,
    transaction: TxParams | None = None,
    fn_args: Sequence[Any] | None = None,
    fn_kwargs: Any | None = None,
) -> TxParams:
    """
    Returns a dictionary of the transaction that could be used to call this
    TODO: make this a public API
    TODO: add new prepare_deploy_transaction API
    """
    pass


def encode_transaction_data(
    w3: Union["AsyncWeb3[Any]", "Web3"],
    abi_element_identifier: ABIElementIdentifier,
    contract_abi: ABI | None = None,
    abi_callable: ABICallable | None = None,
    args: Sequence[Any] | None = None,
    kwargs: Any | None = None,
) -> HexStr:
    pass


def decode_transaction_data(
    fn_abi: ABIFunction,
    data: HexStr,
    normalizers: Sequence[Callable[[TypeStr, Any], tuple[TypeStr, Any]]] = None,
) -> dict[str, Any]:
    pass


def get_constructor_function_info(
    contract_abi: ABI | None = None, constructor_abi: ABIConstructor | None = None
) -> tuple[ABIConstructor, HexStr, tuple[Any, ...]]:
    pass


def get_fallback_function_info(
    contract_abi: ABI | None = None, fallback_abi: ABIFallback | None = None
) -> tuple[ABIFallback, HexStr, tuple[Any, ...]]:
    pass


def get_receive_function_info(
    contract_abi: ABI | None = None, receive_abi: ABIReceive | None = None
) -> tuple[ABIReceive, HexStr, tuple[Any, ...]]:
    pass


def validate_payable(transaction: TxParams, abi_callable: ABICallable) -> None:
    """
    Raise Web3ValidationError if non-zero ether
    is sent to a non-payable function.
    """
    pass


def parse_block_identifier(
    w3: "Web3", block_identifier: BlockIdentifier | None
) -> BlockIdentifier:
    pass


def parse_block_identifier_int(w3: "Web3", block_identifier_int: int) -> BlockNumber:
    pass


async def async_parse_block_identifier(
    async_w3: "AsyncWeb3[Any]", block_identifier: BlockIdentifier
) -> BlockIdentifier:
    pass


async def async_parse_block_identifier_int(
    async_w3: "AsyncWeb3[Any]", block_identifier_int: int
) -> BlockNumber:
    pass


def copy_contract_function(
    contract_function: TContractFn, *args: Any, **kwargs: Any
) -> TContractFn:
    """
    Copy a contract function instance.
    """
    pass


def copy_contract_event(
    contract_event: TContractEvent, *args: Any, **kwargs: Any
) -> TContractEvent:
    """
    Copy a contract function instance.
    """
    pass
