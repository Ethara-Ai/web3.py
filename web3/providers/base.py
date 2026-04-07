import contextvars
import itertools
import logging
import threading
from typing import (
    TYPE_CHECKING,
    Any,
    Callable,
    Optional,
    cast,
)

from eth_utils import (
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
    combine_middleware,
)
from web3.middleware.base import (
    Middleware,
    MiddlewareOnion,
)
from web3.types import (
    RPCEndpoint,
    RPCResponse,
)
from web3.utils import (
    RequestCacheValidationThreshold,
    SimpleCache,
)

if TYPE_CHECKING:
    from web3 import Web3  # noqa: F401
    from web3._utils.batching import (
        RequestBatcher,
    )
    from web3.utils.ccip_url_validation import (
        CcipUrlValidator,
    )


class BaseProvider:
    # Set generic logger for the provider. Override in subclasses for more specificity.
    logger: logging.Logger = logging.getLogger("web3.providers.base.BaseProvider")
    # a tuple of (middleware, request_func)
    _request_func_cache: tuple[tuple[Middleware, ...], Callable[..., RPCResponse]] = (
        None,
        None,
    )

    is_async = False
    has_persistent_connection = False
    global_ccip_read_enabled: bool = True
    ccip_read_max_redirects: int = 4
    ccip_read_allow_http: bool = False
    ccip_read_url_validator: "CcipUrlValidator | None" = None

    def __init__(
        self,
        cache_allowed_requests: bool = False,
        cacheable_requests: set[RPCEndpoint] = None,
        request_cache_validation_threshold: None
        | (RequestCacheValidationThreshold | int | Empty) = empty,
    ) -> None:
        self._request_cache = SimpleCache(1000)
        self._request_cache_lock: threading.Lock = threading.Lock()

        self.cache_allowed_requests = cache_allowed_requests
        self.cacheable_requests = cacheable_requests or CACHEABLE_REQUESTS
        self.request_cache_validation_threshold = request_cache_validation_threshold

        self._batching_context: contextvars.ContextVar[
            Optional["RequestBatcher[Any]"]
        ] = contextvars.ContextVar("batching_context", default=None)
        self._batch_request_func_cache: tuple[
            tuple[Middleware, ...], Callable[..., list[RPCResponse] | RPCResponse]
        ] = (None, None)

    @property
    def _is_batching(self) -> bool:
        """
        Check if the provider is currently batching requests.
        """
        pass

    def request_func(
        self, w3: "Web3", middleware_onion: MiddlewareOnion
    ) -> Callable[..., RPCResponse]:
        """
        @param w3 is the web3 instance
        @param middleware_onion is an iterable of middleware,
            ordered by first to execute
        @returns a function that calls all the middleware and
            eventually self.make_request()
        """
        pass

    def make_request(self, method: RPCEndpoint, params: Any) -> RPCResponse:
        raise NotImplementedError("Providers must implement this method")

    def is_connected(self, show_traceback: bool = False) -> bool:
        raise NotImplementedError("Providers must implement this method")


class JSONBaseProvider(BaseProvider):
    logger = logging.getLogger("web3.providers.base.JSONBaseProvider")

    def __init__(self, **kwargs: Any) -> None:
        super().__init__(**kwargs)
        self.request_counter = itertools.count()

    def encode_rpc_request(self, method: RPCEndpoint, params: Any) -> bytes:
        pass

    @staticmethod
    def decode_rpc_response(raw_response: bytes) -> RPCResponse:
        pass

    def is_connected(self, show_traceback: bool = False) -> bool:
        pass

    #  -- batch requests -- #

    def batch_request_func(
        self, w3: "Web3", middleware_onion: MiddlewareOnion
    ) -> Callable[..., list[RPCResponse] | RPCResponse]:
        pass

    def encode_batch_rpc_request(
        self, requests: list[tuple[RPCEndpoint, Any]]
    ) -> bytes:
        pass

    def make_batch_request(
        self, requests: list[tuple[RPCEndpoint, Any]]
    ) -> list[RPCResponse] | RPCResponse:
        raise NotImplementedError("Providers must implement this method")
