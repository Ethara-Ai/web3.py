import time
from typing import (  # noqa: F401
    TYPE_CHECKING,
    Any,
    Collection,
    Dict,
    Optional,
    Union,
    cast,
)

from toolz import (
    curry,
)

from web3.exceptions import (
    StaleBlockchain,
    Web3ValueError,
)
from web3.middleware.base import (
    Web3Middleware,
    Web3MiddlewareBuilder,
)
from web3.types import (
    BlockData,
    RPCEndpoint,
)

if TYPE_CHECKING:
    from web3 import (  # noqa: F401
        AsyncWeb3,
        Web3,
    )

SKIP_STALECHECK_FOR_METHODS = ("eth_getBlockByNumber",)


def _is_fresh(block: BlockData, allowable_delay: int) -> bool:
    pass


class StalecheckMiddlewareBuilder(Web3MiddlewareBuilder):
    allowable_delay: int
    skip_stalecheck_for_methods: Collection[str]
    cache: dict[str, BlockData | None]

    @staticmethod
    @curry
    def build(
        allowable_delay: int,
        w3: Union["Web3", "AsyncWeb3[Any]"],
        skip_stalecheck_for_methods: Collection[str] = SKIP_STALECHECK_FOR_METHODS,
    ) -> Web3Middleware:
        if allowable_delay <= 0:
            raise Web3ValueError(
                "You must set a positive allowable_delay in seconds for this middleware"
            )
        middleware = StalecheckMiddlewareBuilder(w3)
        middleware.allowable_delay = allowable_delay
        middleware.skip_stalecheck_for_methods = skip_stalecheck_for_methods
        middleware.cache = {"latest": None}
        return middleware

    def request_processor(self, method: "RPCEndpoint", params: Any) -> Any:
        pass

    # -- async -- #

    async def async_request_processor(self, method: "RPCEndpoint", params: Any) -> Any:
        pass
