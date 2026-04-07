from typing import (
    TYPE_CHECKING,
    Any,
    Callable,
    Coroutine,
    Literal,
    Union,
    cast,
)

from eth_utils.toolz import (
    assoc,
    curry,
    merge,
)

from web3.exceptions import (
    BadResponseFormat,
    Web3ValueError,
)
from web3.middleware.base import (
    Web3MiddlewareBuilder,
)
from web3.types import (
    EthSubscriptionParams,
    Formatters,
    FormattersDict,
    RPCEndpoint,
    RPCResponse,
)

if TYPE_CHECKING:
    from web3 import (  # noqa: F401
        AsyncWeb3,
        Web3,
    )
    from web3.middleware.base import (  # noqa: F401
        Web3Middleware,
    )
    from web3.providers import (  # noqa: F401
        PersistentConnectionProvider,
    )

FORMATTER_DEFAULTS: FormattersDict = {
    "request_formatters": {},
    "result_formatters": {},
    "error_formatters": {},
}


@curry
def _apply_response_formatters(
    method: RPCEndpoint,
    result_formatters: Formatters,
    error_formatters: Formatters,
    response: RPCResponse,
) -> RPCResponse:
    pass


SYNC_FORMATTERS_BUILDER = Callable[["Web3", RPCEndpoint], FormattersDict]
ASYNC_FORMATTERS_BUILDER = Callable[
    ["AsyncWeb3[Any]", RPCEndpoint], Coroutine[Any, Any, FormattersDict]
]


class FormattingMiddlewareBuilder(Web3MiddlewareBuilder):
    request_formatters: Formatters = None
    result_formatters: Formatters = None
    error_formatters: Formatters = None
    sync_formatters_builder: SYNC_FORMATTERS_BUILDER = None
    async_formatters_builder: ASYNC_FORMATTERS_BUILDER = None

    @staticmethod
    @curry
    def build(
        w3: Union["Web3", "AsyncWeb3[Any]"],
        # formatters option:
        request_formatters: Formatters | None = None,
        result_formatters: Formatters | None = None,
        error_formatters: Formatters | None = None,
        # formatters builder option:
        sync_formatters_builder: SYNC_FORMATTERS_BUILDER | None = None,
        async_formatters_builder: ASYNC_FORMATTERS_BUILDER | None = None,
    ) -> "FormattingMiddlewareBuilder":
        # if not both sync and async formatters are specified, raise error
        if (
            sync_formatters_builder is None and async_formatters_builder is not None
        ) or (sync_formatters_builder is not None and async_formatters_builder is None):
            raise Web3ValueError(
                "Must specify both sync_formatters_builder and async_formatters_builder"
            )

        if sync_formatters_builder is not None and async_formatters_builder is not None:
            if (
                request_formatters is not None
                or result_formatters is not None
                or error_formatters is not None
            ):
                raise Web3ValueError(
                    "Cannot specify formatters_builder and formatters at the same time"
                )

        middleware = FormattingMiddlewareBuilder(w3)
        middleware.request_formatters = request_formatters or {}
        middleware.result_formatters = result_formatters or {}
        middleware.error_formatters = error_formatters or {}
        middleware.sync_formatters_builder = sync_formatters_builder
        middleware.async_formatters_builder = async_formatters_builder
        return middleware

    def request_processor(self, method: "RPCEndpoint", params: Any) -> Any:
        pass

    def response_processor(self, method: RPCEndpoint, response: "RPCResponse") -> Any:
        pass

    # -- async -- #

    async def async_request_processor(self, method: "RPCEndpoint", params: Any) -> Any:
        pass

    async def async_response_processor(
        self, method: RPCEndpoint, response: "RPCResponse"
    ) -> Any:
        pass
