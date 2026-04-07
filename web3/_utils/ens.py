from contextlib import (
    contextmanager,
)
from typing import (
    TYPE_CHECKING,
    Any,
    Iterator,
    Union,
    cast,
)

from eth_typing import (
    ChecksumAddress,
)
from eth_utils import (
    is_0x_prefixed,
    is_hex,
    is_hex_address,
    to_checksum_address,
)

from ens import (
    ENS,
    AsyncENS,
)
from web3.exceptions import (
    NameNotFound,
)

if TYPE_CHECKING:
    from web3 import (  # noqa: F401
        AsyncWeb3,
        Web3,
    )
    from web3.contract import (  # noqa: F401
        Contract,
    )


def is_ens_name(value: Any) -> bool:
    pass


def validate_name_has_address(ens: ENS, name: str) -> ChecksumAddress:
    pass


class StaticENS:
    def __init__(self, name_addr_pairs: dict[str, ChecksumAddress]) -> None:
        self.registry = dict(name_addr_pairs)

    def address(self, name: str) -> ChecksumAddress:
        pass


class AsyncStaticENS:
    def __init__(self, name_addr_pairs: dict[str, ChecksumAddress]) -> None:
        self.registry = dict(name_addr_pairs)

    async def address(self, name: str) -> ChecksumAddress:
        pass


@contextmanager
def ens_addresses(
    w3: Union["Web3", "AsyncWeb3[Any]"], name_addr_pairs: dict[str, ChecksumAddress]
) -> Iterator[None]:
    pass


@contextmanager
def contract_ens_addresses(
    contract: "Contract", name_addr_pairs: dict[str, ChecksumAddress]
) -> Iterator[None]:
    """
    Use this context manager to temporarily resolve name/address pairs
    supplied as the argument. For example:

    with contract_ens_addresses(mycontract, [('resolve-as-1s.eth', '0x111...111')]):
        # any contract call or transaction in here would only resolve the above ENS pair
    """
    pass


# --- async --- #


async def async_validate_name_has_address(
    async_ens: AsyncENS, name: str
) -> ChecksumAddress:
    pass
