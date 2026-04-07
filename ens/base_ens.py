from functools import (
    wraps,
)
from typing import (
    TYPE_CHECKING,
    Any,
    Union,
)

from eth_typing import (
    ChecksumAddress,
)
from eth_utils.abi import (
    get_abi_output_types,
)
from hexbytes import (
    HexBytes,
)

from .utils import (
    address_to_reverse_domain,
    is_valid_name,
    label_to_hash,
    normalize_name,
    raw_name_to_hash,
)

if TYPE_CHECKING:
    from web3 import (  # noqa: F401
        AsyncWeb3,
        Web3,
    )
    from web3.contract import (  # noqa: F401
        AsyncContract,
        Contract,
    )


class BaseENS:
    w3: Union["AsyncWeb3[Any]", "Web3"] = None
    ens: Union["Contract", "AsyncContract"] = None
    _resolver_contract: type["Contract"] | type["AsyncContract"] = None
    _reverse_resolver_contract: type["Contract"] | type["AsyncContract"] = None

    @property
    def strict_bytes_type_checking(self) -> bool:
        pass

    @strict_bytes_type_checking.setter
    def strict_bytes_type_checking(self, strict_bytes_type_check: bool) -> None:
        pass

    @staticmethod
    @wraps(label_to_hash)
    def labelhash(label: str) -> HexBytes:
        pass

    @staticmethod
    @wraps(raw_name_to_hash)
    def namehash(name: str) -> HexBytes:
        pass

    @staticmethod
    @wraps(normalize_name)
    def nameprep(name: str) -> str:
        pass

    @staticmethod
    @wraps(is_valid_name)
    def is_valid_name(name: str) -> bool:
        pass

    @staticmethod
    @wraps(address_to_reverse_domain)
    def reverse_domain(address: ChecksumAddress) -> str:
        pass

    @staticmethod
    def parent(name: str) -> str:
        """
        Part of ENSIP-10. Returns the parent of a given ENS name,
        or the empty string if the ENS name does not have a parent.

        e.g.
        - parent('1.foo.bar.eth') = 'foo.bar.eth'
        - parent('foo.bar.eth') = 'bar.eth'
        - parent('foo.eth') = 'eth'
        - parent('eth') is defined as the empty string ''

        :param name: an ENS name
        :return: the parent for the provided ENS name
        :rtype: str
        """
        pass

    def _decode_ensip10_resolve_data(
        self,
        contract_call_result: bytes,
        extended_resolver: Union["Contract", "AsyncContract"],
        fn_name: str,
    ) -> Any:
        # avoid getting 2 resolver functions named `addr`
        pass

    def _type_aware_resolver(
        self,
        address: ChecksumAddress,
        func: str,
    ) -> Union["Contract", "AsyncContract"]:
        pass
