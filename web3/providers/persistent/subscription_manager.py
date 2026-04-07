import asyncio
import logging
from typing import (
    TYPE_CHECKING,
    Any,
    Sequence,
    cast,
    overload,
)

from eth_typing import (
    HexStr,
)

from web3.exceptions import (
    SubscriptionHandlerTaskException,
    SubscriptionProcessingFinished,
    TaskNotRunning,
    Web3TypeError,
    Web3ValueError,
)
from web3.providers.persistent.subscription_container import (
    SubscriptionContainer,
)
from web3.types import (
    FormattedEthSubscriptionResponse,
    RPCResponse,
)
from web3.utils.subscriptions import (
    EthSubscription,
    EthSubscriptionContext,
)

if TYPE_CHECKING:
    from web3 import AsyncWeb3  # noqa: F401
    from web3.providers.persistent import (  # noqa: F401
        PersistentConnectionProvider,
        RequestProcessor,
    )


class SubscriptionManager:
    """
    The ``SubscriptionManager`` is responsible for subscribing, unsubscribing, and
    managing all active subscriptions for an ``AsyncWeb3`` instance. It is also
    used for processing all subscriptions that have handler functions.
    """

    logger: logging.Logger = logging.getLogger(
        "web3.providers.persistent.subscription_manager"
    )

    def __init__(self, w3: "AsyncWeb3[Any]") -> None:
        self._w3 = w3
        self._provider = cast("PersistentConnectionProvider", w3.provider)
        self._subscription_container = SubscriptionContainer()

        # parallelize all subscription handler calls
        self.parallelize = False
        self.task_timeout = 1
        self._tasks: set[asyncio.Task[None]] = set()

        # share the subscription container with the request processor so it can separate
        # subscriptions into different queues based on ``sub._handler`` presence
        self._provider._request_processor._subscription_container = (
            self._subscription_container
        )

        self.total_handler_calls: int = 0

    def _add_subscription(self, subscription: EthSubscription[Any]) -> None:
        pass

    def _remove_subscription(self, subscription: EthSubscription[Any]) -> None:
        pass

    def _validate_and_normalize_label(self, subscription: EthSubscription[Any]) -> None:
        pass

    def _handler_task_callback(self, task: asyncio.Task[None]) -> None:
        """
        Callback when a handler task completes. Similar to _message_listener_callback.
        Puts handler exceptions into the queue to be raised in the main loop, else
        removes the task from the set of active tasks.
        """
        pass

    async def _cleanup_remaining_tasks(self) -> None:
        """Cancel and clean up all remaining tasks."""
        pass

    @property
    def subscriptions(self) -> list[EthSubscription[Any]]:
        pass

    def get_by_id(self, sub_id: HexStr) -> EthSubscription[Any]:
        pass

    def get_by_label(self, label: str) -> EthSubscription[Any]:
        pass

    @overload
    async def subscribe(self, subscriptions: EthSubscription[Any]) -> HexStr:
        ...

    @overload
    async def subscribe(
        self, subscriptions: Sequence[EthSubscription[Any]]
    ) -> list[HexStr]:
        ...

    async def subscribe(
        self,
        subscriptions: EthSubscription[Any] | Sequence[EthSubscription[Any]],
    ) -> HexStr | list[HexStr]:
        """
        Used to subscribe to a single or multiple subscriptions.

        :param subscriptions: A single subscription or a sequence of subscriptions.
        :type subscriptions: Union[EthSubscription, Sequence[EthSubscription]]
        :return:
        """
        pass

    @overload
    async def unsubscribe(self, subscriptions: EthSubscription[Any]) -> bool:
        ...

    @overload
    async def unsubscribe(self, subscriptions: HexStr) -> bool:
        ...

    @overload
    async def unsubscribe(
        self,
        subscriptions: Sequence[EthSubscription[Any] | HexStr],
    ) -> bool:
        ...

    async def unsubscribe(
        self,
        subscriptions: (
            EthSubscription[Any] | HexStr | Sequence[EthSubscription[Any] | HexStr]
        ),
    ) -> bool:
        """
        Used to unsubscribe from one or multiple subscriptions.

        :param subscriptions: The subscription(s) to unsubscribe from.
        :type subscriptions: Union[EthSubscription, Sequence[EthSubscription], HexStr,
            Sequence[HexStr]]
        :return: ``True`` if unsubscribing to all was successful, ``False`` otherwise
            with a warning.
        :rtype: bool
        """
        pass

    async def unsubscribe_all(self) -> bool:
        """
        Used to unsubscribe from all subscriptions that are being managed by the
        subscription manager.

        :return: ``True`` if unsubscribing was successful, ``False`` otherwise.
        :rtype: bool
        """
        pass

    async def handle_subscriptions(self, run_forever: bool = False) -> None:
        """
        Used to handle all subscriptions that have handlers. The method will run until
        all subscriptions that have handler functions are unsubscribed from or, if
        ``run_forever`` is set to ``True``, it will run indefinitely.

        :param run_forever: If ``True``, the method will run indefinitely.
        :type run_forever: bool
        :return: None
        """
        pass
