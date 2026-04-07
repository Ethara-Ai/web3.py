import asyncio
import logging
from typing import (
    TYPE_CHECKING,
    Any,
    AsyncGenerator,
    Callable,
    Coroutine,
    Sequence,
    Union,
    cast,
)

from eth_utils.toolz import (
    pipe,
)
from hexbytes import (
    HexBytes,
)

from web3._utils.batching import (
    RequestBatcher,
)
from web3._utils.caching import (
    generate_cache_key,
)
from web3._utils.compat import (
    Self,
)
from web3._utils.formatters import (
    apply_null_result_formatters,
)
from web3._utils.validation import (
    raise_error_for_batch_response,
    validate_rpc_response_and_raise_if_error,
)
from web3.datastructures import (
    NamedElementOnion,
)
from web3.exceptions import (
    ProviderConnectionError,
    TaskNotRunning,
    Web3TypeError,
)
from web3.method import (
    Method,
)
from web3.middleware import (
    AttributeDictMiddleware,
    BufferedGasEstimateMiddleware,
    ENSNameToAddressMiddleware,
    GasPriceStrategyMiddleware,
    ValidationMiddleware,
)
from web3.middleware.base import (
    Middleware,
    MiddlewareOnion,
)
from web3.module import (
    apply_result_formatters,
)
from web3.providers import (
    AutoProvider,
    JSONBaseProvider,
    PersistentConnectionProvider,
)
from web3.providers.async_base import (
    AsyncJSONBaseProvider,
)
from web3.types import (
    FormattedEthSubscriptionResponse,
    RPCEndpoint,
    RPCRequest,
    RPCResponse,
)

if TYPE_CHECKING:
    from web3.main import (  # noqa: F401
        AsyncWeb3,
        Web3,
    )
    from web3.middleware.base import (  # noqa: F401
        Web3Middleware,
    )
    from web3.providers import (  # noqa: F401
        AsyncBaseProvider,
        BaseProvider,
    )
    from web3.providers.persistent.request_processor import (  # noqa: F401
        RequestProcessor,
    )


NULL_RESPONSES = [None, HexBytes("0x"), "0x"]


class RequestManager:
    logger = logging.getLogger("web3.manager.RequestManager")

    middleware_onion: Union["MiddlewareOnion", NamedElementOnion[None, None]]

    def __init__(
        self,
        w3: Union["AsyncWeb3[Any]", "Web3"],
        provider: Union["BaseProvider", "AsyncBaseProvider"] | None = None,
        middleware: Sequence[tuple[Middleware, str]] | None = None,
    ) -> None:
        self.w3 = w3

        if provider is None:
            self.provider = AutoProvider()
        else:
            self.provider = provider

        if middleware is None:
            middleware = self.get_default_middleware()

        self.middleware_onion = NamedElementOnion(middleware)

        if isinstance(provider, PersistentConnectionProvider):
            # set up the request processor to be able to properly process ordered
            # responses from the persistent connection as FIFO
            provider = cast(PersistentConnectionProvider, self.provider)
            self._request_processor: RequestProcessor = provider._request_processor

    @property
    def provider(self) -> Union["BaseProvider", "AsyncBaseProvider"]:
        pass

    @provider.setter
    def provider(self, provider: Union["BaseProvider", "AsyncBaseProvider"]) -> None:
        pass

    @staticmethod
    def get_default_middleware() -> list[tuple[Middleware, str]]:
        """
        List the default middleware for the request manager.
        Documentation should remain in sync with these defaults.
        """
        pass

    #
    # Provider requests and response
    #
    def _make_request(
        self, method: RPCEndpoint | Callable[..., RPCEndpoint], params: Any
    ) -> RPCResponse:
        pass

    async def _coro_make_request(
        self, method: RPCEndpoint | Callable[..., RPCEndpoint], params: Any
    ) -> RPCResponse:
        pass

    #
    # formatted_response parses and validates JSON-RPC responses for expected
    # properties (result or an error) with the expected types.
    #
    # Required properties are not strictly enforced to further determine which
    # exception to raise for specific cases.
    #
    # See also: https://www.jsonrpc.org/specification
    #
    def formatted_response(
        self,
        response: RPCResponse,
        params: Any,
        error_formatters: Callable[..., Any] | None = None,
        null_result_formatters: Callable[..., Any] | None = None,
    ) -> Any:
        pass

    def request_blocking(
        self,
        method: RPCEndpoint | Callable[..., RPCEndpoint],
        params: Any,
        error_formatters: Callable[..., Any] | None = None,
        null_result_formatters: Callable[..., Any] | None = None,
    ) -> Any:
        """
        Make a synchronous request using the provider
        """
        pass

    async def coro_request(
        self,
        method: RPCEndpoint | Callable[..., RPCEndpoint],
        params: Any,
        error_formatters: Callable[..., Any] | None = None,
        null_result_formatters: Callable[..., Any] | None = None,
    ) -> Any:
        """
        Coroutine for making a request using the provider
        """
        pass

    # -- batch requests management -- #

    def _batch_requests(self) -> RequestBatcher[Method[Callable[..., Any]]]:
        """
        Context manager for making batch requests
        """
        pass

    def _make_batch_request(
        self, requests_info: list[tuple[tuple["RPCEndpoint", Any], tuple[Any, ...]]]
    ) -> list[RPCResponse]:
        """
        Make a batch request using the provider
        """
        pass

    async def _async_make_batch_request(
        self,
        requests_info: list[
            Coroutine[Any, Any, tuple[tuple["RPCEndpoint", Any], tuple[Any]]]
        ],
    ) -> list[RPCResponse]:
        """
        Make an asynchronous batch request using the provider
        """
        pass

    async def _async_send_batch(
        self, requests: list[tuple["RPCEndpoint", Any]]
    ) -> list[RPCRequest]:
        """
        Send a batch request via socket.
        """
        pass

    async def _async_recv_batch(self, requests: list[RPCRequest]) -> list[RPCResponse]:
        """
        Receive a batch request via socket.
        """
        pass

    async def _async_make_socket_batch_request(
        self,
        requests_info: list[
            Coroutine[Any, Any, tuple[tuple["RPCEndpoint", Any], tuple[Any, ...]]]
        ],
    ) -> list[RPCResponse]:
        """
        Send and receive a batch request via a socket.
        """
        pass

    def _format_batched_response(
        self,
        requests_info: tuple[tuple[RPCEndpoint, Any], Sequence[Any]],
        response: RPCResponse,
    ) -> RPCResponse:
        pass

    # -- persistent connection -- #

    async def socket_request(
        self,
        method: RPCEndpoint,
        params: Any,
        response_formatters: None
        | (
            tuple[dict[str, Callable[..., Any]], Callable[..., Any], Callable[..., Any]]
        ) = None,
    ) -> RPCResponse:
        pass

    async def send(self, method: RPCEndpoint, params: Any) -> RPCRequest:
        pass

    async def recv_for_request(self, rpc_request: RPCRequest) -> RPCResponse:
        pass

    async def recv(self) -> RPCResponse | FormattedEthSubscriptionResponse:
        pass

    def _persistent_message_stream(self) -> "_AsyncPersistentMessageStream":
        pass

    async def _get_next_message(self) -> FormattedEthSubscriptionResponse:
        pass

    async def _message_stream(
        self,
    ) -> AsyncGenerator[FormattedEthSubscriptionResponse, None]:
        pass

    async def _process_response(
        self, response: RPCResponse
    ) -> RPCResponse | FormattedEthSubscriptionResponse:
        pass


class _AsyncPersistentMessageStream:
    """
    Async generator for pulling subscription responses from the request processor
    subscription queue. This abstraction is necessary to define the `__aiter__()`
    method required for use with "async for" loops.
    """

    def __init__(self, manager: RequestManager, *args: Any, **kwargs: Any) -> None:
        self.manager = manager
        self.provider: PersistentConnectionProvider = cast(
            PersistentConnectionProvider, manager._provider
        )
        super().__init__(*args, **kwargs)

    def __aiter__(self) -> Self:
        return self

    async def __anext__(self) -> FormattedEthSubscriptionResponse:
        return await self.manager._get_next_message()
