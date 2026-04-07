import itertools
from typing import (
    TYPE_CHECKING,
    Any,
    Callable,
    Sequence,
    Union,
    cast,
)

from eth_abi.exceptions import (
    DecodingError,
)
from eth_typing import (
    ABI,
    ABICallable,
    ABIFunction,
    ChecksumAddress,
    TypeStr,
)
from eth_utils.abi import (
    abi_to_signature,
    filter_abi_by_type,
    get_abi_output_types,
)
from eth_utils.toolz import (
    compose,
    curry,
)
from hexbytes import (
    HexBytes,
)

from web3._utils.abi import (
    map_abi_data,
    named_tree,
    recursive_dict_to_namedtuple,
)
from web3._utils.async_transactions import (
    async_fill_transaction_defaults,
)
from web3._utils.batching import (
    BatchRequestInformation,
)
from web3._utils.contracts import (
    prepare_transaction,
)
from web3._utils.normalizers import (
    BASE_RETURN_NORMALIZERS,
)
from web3._utils.transactions import (
    fill_transaction_defaults,
)
from web3.exceptions import (
    BadFunctionCallOutput,
    Web3ValueError,
)
from web3.types import (
    ABIElementIdentifier,
    BlockIdentifier,
    StateOverride,
    TContractEvent,
    TContractFn,
    TxParams,
)
from web3.utils.abi import (
    get_abi_element,
)

if TYPE_CHECKING:
    from web3 import (  # noqa: F401
        AsyncWeb3,
        Web3,
    )
    from web3.providers.persistent import (  # noqa: F401
        PersistentConnectionProvider,
    )

ACCEPTABLE_EMPTY_STRINGS = ["0x", b"0x", "", b""]


@curry
def format_contract_call_return_data_curried(
    async_w3: Union["AsyncWeb3[Any]", "Web3"],
    decode_tuples: bool,
    fn_abi: ABICallable,
    abi_element_identifier: ABIElementIdentifier,
    normalizers: tuple[Callable[..., Any], ...],
    output_types: Sequence[TypeStr],
    return_data: Any,
) -> Any:
    """
    Helper function for formatting contract call return data for batch requests. Curry
    with all arguments except `return_data` and process `return_data` once it is
    available.
    """
    pass


def call_contract_function(
    w3: "Web3",
    address: ChecksumAddress,
    normalizers: tuple[Callable[..., Any], ...],
    abi_element_identifier: ABIElementIdentifier,
    transaction: TxParams,
    block_id: BlockIdentifier | None = None,
    contract_abi: ABI | None = None,
    abi_callable: ABICallable | None = None,
    state_override: StateOverride | None = None,
    ccip_read_enabled: bool | None = None,
    decode_tuples: bool | None = False,
    *args: Any,
    **kwargs: Any,
) -> Any:
    """
    Helper function for interacting with a contract function using the
    `eth_call` API.
    """
    pass


def transact_with_contract_function(
    address: ChecksumAddress,
    w3: "Web3",
    abi_element_identifier: ABIElementIdentifier | None = None,
    transaction: TxParams | None = None,
    contract_abi: ABI | None = None,
    fn_abi: ABIFunction | None = None,
    *args: Any,
    **kwargs: Any,
) -> HexBytes:
    """
    Helper function for interacting with a contract function by sending a
    transaction.
    """
    pass


def estimate_gas_for_function(
    address: ChecksumAddress,
    w3: "Web3",
    abi_element_identifier: ABIElementIdentifier | None = None,
    transaction: TxParams | None = None,
    contract_abi: ABI | None = None,
    fn_abi: ABIFunction | None = None,
    block_identifier: BlockIdentifier | None = None,
    state_override: StateOverride | None = None,
    *args: Any,
    **kwargs: Any,
) -> int:
    """
    Estimates gas cost a function call would take.

    Don't call this directly, instead use :meth:`Contract.estimate_gas`
    on your contract instance.
    """
    pass


def build_transaction_for_function(
    address: ChecksumAddress,
    w3: "Web3",
    abi_element_identifier: ABIElementIdentifier | None = None,
    transaction: TxParams | None = None,
    contract_abi: ABI | None = None,
    fn_abi: ABIFunction | None = None,
    *args: Any,
    **kwargs: Any,
) -> TxParams:
    """
    Builds a dictionary with the fields required to make the given transaction

    Don't call this directly, instead use :meth:`Contract.build_transaction`
    on your contract instance.
    """
    pass


def find_functions_by_identifier(
    contract_abi: ABI,
    w3: Union["Web3", "AsyncWeb3[Any]"],
    address: ChecksumAddress,
    callable_check: Callable[..., Any],
    function_type: type[TContractFn],
) -> list[TContractFn]:
    """
    Given a contract ABI, return a list of TContractFunction instances.
    """
    pass


def get_function_by_identifier(
    fns: Sequence[TContractFn], identifier: str
) -> TContractFn:
    """
    Check that the provided list of TContractFunction instances contains one element and
    return it.
    """
    pass


def find_events_by_identifier(
    contract_abi: ABI,
    w3: Union["Web3", "AsyncWeb3[Any]"],
    address: ChecksumAddress,
    callable_check: Callable[..., Any],
    event_type: type[TContractEvent],
) -> list[TContractEvent]:
    """
    Given a contract ABI, return a list of TContractEvent instances.
    """
    pass


def get_event_by_identifier(
    events: Sequence[TContractEvent], identifier: str
) -> TContractEvent:
    """
    Check that the provided list of TContractEvent instances contains one element and
    return it.
    """
    pass


# --- async --- #


async def async_call_contract_function(
    async_w3: "AsyncWeb3[Any]",
    address: ChecksumAddress,
    normalizers: tuple[Callable[..., Any], ...],
    abi_element_identifier: ABIElementIdentifier,
    transaction: TxParams,
    block_id: BlockIdentifier | None = None,
    contract_abi: ABI | None = None,
    fn_abi: ABIFunction | None = None,
    state_override: StateOverride | None = None,
    ccip_read_enabled: bool | None = None,
    decode_tuples: bool | None = False,
    *args: Any,
    **kwargs: Any,
) -> Any:
    """
    Helper function for interacting with a contract function using the
    `eth_call` API.
    """
    pass


async def async_transact_with_contract_function(
    address: ChecksumAddress,
    async_w3: "AsyncWeb3[Any]",
    abi_element_identifier: ABIElementIdentifier | None = None,
    transaction: TxParams | None = None,
    contract_abi: ABI | None = None,
    fn_abi: ABIFunction | None = None,
    *args: Any,
    **kwargs: Any,
) -> HexBytes:
    """
    Helper function for interacting with a contract function by sending a
    transaction.
    """
    pass


async def async_estimate_gas_for_function(
    address: ChecksumAddress,
    async_w3: "AsyncWeb3[Any]",
    abi_element_identifier: ABIElementIdentifier | None = None,
    transaction: TxParams | None = None,
    contract_abi: ABI | None = None,
    fn_abi: ABIFunction | None = None,
    block_identifier: BlockIdentifier | None = None,
    state_override: StateOverride | None = None,
    *args: Any,
    **kwargs: Any,
) -> int:
    """
    Estimates gas cost a function call would take.

    Don't call this directly, instead use :meth:`Contract.estimate_gas`
    on your contract instance.
    """
    pass


async def async_build_transaction_for_function(
    address: ChecksumAddress,
    async_w3: "AsyncWeb3[Any]",
    abi_element_identifier: ABIElementIdentifier | None = None,
    transaction: TxParams | None = None,
    contract_abi: ABI | None = None,
    fn_abi: ABIFunction | None = None,
    *args: Any,
    **kwargs: Any,
) -> TxParams:
    """
    Builds a dictionary with the fields required to make the given transaction

    Don't call this directly, instead use :meth:`Contract.build_transaction`
    on your contract instance.
    """
    pass
