import asyncio
import contextvars
import itertools
import logging
from typing import (
    TYPE_CHECKING,
    Any,
    Callable,
    Coroutine,
    Optional,
    cast,
)

from eth_utils import (
    is_text,
    to_bytes,
    to_text,
)

from web3._utils.caching import (
    CACHEABLE_REQUESTS,
)
from web3._utils.empty import (
    Empty,
    empty,
)
from web3._utils.encoding import (
    FriendlyJsonSerde,
    Web3JsonEncoder,
)
from web3.exceptions import (
    ProviderConnectionError,
)
from web3.middleware import (
    async_combine_middleware,
)
from web3.middleware.base import (
    Middleware,
    MiddlewareOnion,
)
from web3.types import (
    RPCEndpoint,
    RPCRequest,
    RPCResponse,
)
from web3.utils import (
    RequestCacheValidationThreshold,
    SimpleCache,
)

if TYPE_CHECKING:
    from websockets.asyncio.client import (
        ClientConnection,
    )

    from web3 import (  # noqa: F401
        AsyncWeb3,
        WebSocketProvider,
    )
    from web3._utils.batching import (  # noqa: F401
        RequestBatcher,
    )
    from web3.providers.persistent import (  # noqa: F401
        RequestProcessor,
    )
    from web3.utils.ccip_url_validation import (
        AsyncCcipUrlValidator,
    )


class AsyncBaseProvider:
    # Set generic logger for the provider. Override in subclasses for more specificity.
    logger: logging.Logger = logging.getLogger(
        "web3.providers.async_base.AsyncBaseProvider"
    )
    _request_func_cache: tuple[
        tuple[Middleware, ...], Callable[..., Coroutine[Any, Any, RPCResponse]]
    ] = (None, None)

    is_async = True
    has_persistent_connection = False
    global_ccip_read_enabled: bool = True
    ccip_read_max_redirects: int = 4
    ccip_read_allow_http: bool = False
    ccip_read_url_validator: "AsyncCcipUrlValidator | None" = None

    def __init__(
        self,
        cache_allowed_requests: bool = False,
        cacheable_requests: set[RPCEndpoint] = None,
        request_cache_validation_threshold: None
        | (RequestCacheValidationThreshold | int | Empty) = empty,
    ) -> None:
        self._request_cache = SimpleCache(1000)
        self._request_cache_lock: asyncio.Lock = asyncio.Lock()

        self.cache_allowed_requests = cache_allowed_requests
        self.cacheable_requests = cacheable_requests or CACHEABLE_REQUESTS
        self.request_cache_validation_threshold = request_cache_validation_threshold

        self._batching_context: contextvars.ContextVar[
            Optional["RequestBatcher[Any]"]
        ] = contextvars.ContextVar("batching_context", default=None)
        self._batch_request_func_cache: tuple[
            tuple[Middleware, ...],
            Callable[..., Coroutine[Any, Any, list[RPCResponse] | RPCResponse]],
        ] = (None, None)

    @property
    def _is_batching(self) -> bool:
        pass

    async def request_func(
        self, async_w3: "AsyncWeb3[Any]", middleware_onion: MiddlewareOnion
    ) -> Callable[..., Coroutine[Any, Any, RPCResponse]]:
        pass

    async def batch_request_func(
        self, async_w3: "AsyncWeb3[Any]", middleware_onion: MiddlewareOnion
    ) -> Callable[..., Coroutine[Any, Any, list[RPCResponse] | RPCResponse]]:
        pass

    async def make_request(self, method: RPCEndpoint, params: Any) -> RPCResponse:
        raise NotImplementedError("Providers must implement this method")

    async def make_batch_request(
        self, requests: list[tuple[RPCEndpoint, Any]]
    ) -> list[RPCResponse] | RPCResponse:
        raise NotImplementedError("Providers must implement this method")

    async def is_connected(self, show_traceback: bool = False) -> bool:
        raise NotImplementedError("Providers must implement this method")

    # -- persistent connection providers -- #

    _request_processor: "RequestProcessor"
    _message_listener_task: "asyncio.Task[None]"
    _listen_event: "asyncio.Event"

    async def connect(self) -> None:
        raise NotImplementedError(
            "Persistent connection providers must implement this method"
        )

    async def disconnect(self) -> None:
        raise NotImplementedError(
            "Persistent connection providers must implement this method"
        )

    # WebSocket typing
    _ws: "ClientConnection"

    # IPC typing
    _reader: asyncio.StreamReader | None
    _writer: asyncio.StreamWriter | None


class AsyncJSONBaseProvider(AsyncBaseProvider):
    def __init__(self, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.request_counter = itertools.count()

    def form_request(self, method: RPCEndpoint, params: Any = None) -> RPCRequest:
        pass

    @staticmethod
    def encode_rpc_dict(rpc_dict: RPCRequest) -> bytes:
        pass

    def encode_rpc_request(self, method: RPCEndpoint, params: Any) -> bytes:
        pass

    @staticmethod
    def decode_rpc_response(raw_response: bytes) -> RPCResponse:
        pass

    async def is_connected(self, show_traceback: bool = False) -> bool:
        pass

    # -- batch requests -- #

    def encode_batch_rpc_request(
        self, requests: list[tuple[RPCEndpoint, Any]]
    ) -> bytes:
        pass

    def encode_batch_request_dicts(self, request_dicts: list[RPCRequest]) -> bytes:
        pass
