from typing import (
    TYPE_CHECKING,
    Any,
    Sequence,
    cast,
)

from toolz import (
    merge,
)

from web3._utils.normalizers import (
    abi_ens_resolver,
    async_abi_ens_resolver,
)
from web3._utils.rpc_abi import (
    RPC_ABIS,
    abi_request_formatters,
)
from web3.types import (
    RPCEndpoint,
)

from .._utils.abi import (
    abi_data_tree,
    async_data_tree_map,
    strip_abi_type,
)
from .._utils.formatters import (
    recursive_map,
)
from ..exceptions import (
    Web3TypeError,
)
from .base import (
    Web3Middleware,
)
from .formatting import (
    FormattingMiddlewareBuilder,
)

if TYPE_CHECKING:
    from web3 import (  # noqa: F401
        AsyncWeb3,
        Web3,
    )


def _is_logs_subscription_with_optional_args(method: RPCEndpoint, params: Any) -> bool:
    pass


async def async_format_all_ens_names_to_address(
    async_web3: "AsyncWeb3[Any]",
    abi_types_for_method: Sequence[Any],
    data: Sequence[Any],
) -> Sequence[Any]:
    # provide a stepwise version of what the curried formatters do
    pass


async def async_apply_ens_to_address_conversion(
    async_web3: "AsyncWeb3[Any]",
    params: Any,
    abi_types_for_method: Sequence[str] | dict[str, str],
) -> Any:
    pass


class ENSNameToAddressMiddleware(Web3Middleware):
    _formatting_middleware = None

    def request_processor(self, method: "RPCEndpoint", params: Any) -> Any:
        pass

    # -- async -- #

    async def async_request_processor(self, method: "RPCEndpoint", params: Any) -> Any:
        pass
