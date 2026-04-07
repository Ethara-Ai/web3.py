from typing import (
    TYPE_CHECKING,
    Any,
    cast,
)

from eth_utils.toolz import (
    assoc,
)

from web3._utils.async_transactions import (
    get_buffered_gas_estimate as async_get_buffered_gas_estimate,
)
from web3._utils.transactions import (
    get_buffered_gas_estimate,
)
from web3.middleware.base import (
    Web3Middleware,
)
from web3.types import (
    RPCEndpoint,
)

if TYPE_CHECKING:
    from web3.main import (  # noqa: F401
        AsyncWeb3,
        Web3,
    )


class BufferedGasEstimateMiddleware(Web3Middleware):
    """
    Includes a gas estimate for all transactions that do not already have a gas value.
    """

    def request_processor(self, method: "RPCEndpoint", params: Any) -> Any:
        pass

    # -- async -- #

    async def async_request_processor(self, method: "RPCEndpoint", params: Any) -> Any:
        pass
