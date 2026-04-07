import asyncio
from typing import (
    TYPE_CHECKING,
    Any,
    Callable,
    TypeVar,
)

from web3._utils.batching import (
    BATCH_REQUEST_ID,
)
from web3._utils.caching import (
    RequestInformation,
    generate_cache_key,
)
from web3.exceptions import (
    SubscriptionProcessingFinished,
    TaskNotRunning,
    Web3ValueError,
)
from web3.providers.persistent.subscription_manager import (
    SubscriptionContainer,
)
from web3.types import (
    RPCEndpoint,
    RPCId,
    RPCResponse,
)
from web3.utils import (
    SimpleCache,
)

if TYPE_CHECKING:
    from web3.providers.persistent import (
        PersistentConnectionProvider,
    )

T = TypeVar("T")


class TaskReliantQueue(asyncio.Queue[T]):
    """
    A queue that relies on a task to be running to process items in the queue.
    """

    async def get(self) -> T:
        item = await super().get()
        if isinstance(item, Exception):
            # if the item is an exception, raise it so the task can handle this case
            # more gracefully
            raise item
        return item


class RequestProcessor:
    _subscription_queue_synced_with_ws_stream: bool = False

    # set by the subscription manager when it is initialized
    _subscription_container: SubscriptionContainer | None = None

    def __init__(
        self,
        provider: "PersistentConnectionProvider",
        subscription_response_queue_size: int = 500,
        request_information_cache_size: int = 500,
    ) -> None:
        self._provider = provider
        self._request_information_cache: SimpleCache = SimpleCache(
            request_information_cache_size
        )
        self._request_response_cache: SimpleCache = SimpleCache(500)
        self._subscription_response_queue: TaskReliantQueue[
            RPCResponse | TaskNotRunning
        ] = TaskReliantQueue(maxsize=subscription_response_queue_size)
        self._handler_subscription_queue: TaskReliantQueue[
            RPCResponse | TaskNotRunning | SubscriptionProcessingFinished
        ] = TaskReliantQueue(maxsize=subscription_response_queue_size)

    @property
    def active_subscriptions(self) -> dict[str, Any]:
        pass

    # request information cache

    def cache_request_information(
        self,
        request_id: RPCId | None,
        method: RPCEndpoint,
        params: Any,
        response_formatters: tuple[
            dict[str, Callable[..., Any]] | Callable[..., Any],
            Callable[..., Any],
            Callable[..., Any],
        ],
    ) -> str | None:
        pass

    def pop_cached_request_information(
        self, cache_key: str
    ) -> RequestInformation | None:
        pass

    def get_request_information_for_response(
        self,
        response: RPCResponse,
    ) -> RequestInformation:
        pass

    def append_middleware_response_processor(
        self,
        response: RPCResponse,
        middleware_response_processor: Callable[..., Any],
    ) -> None:
        pass

    # raw response cache

    def _is_batch_response(self, raw_response: list[RPCResponse] | RPCResponse) -> bool:
        pass

    async def cache_raw_response(
        self, raw_response: Any, subscription: bool = False
    ) -> None:
        pass

    async def pop_raw_response(
        self, cache_key: str = None, subscription: bool = False
    ) -> Any:
        pass

    # cache methods

    def _reset_handler_subscription_queue(self) -> None:
        pass

    def clear_caches(self) -> None:
        """Clear the request processor caches."""
        pass
