from typing import (
    Any,
    Iterator,
)

from eth_typing import (
    HexStr,
)

from web3.utils import (
    EthSubscription,
)


class SubscriptionContainer:
    def __init__(self) -> None:
        self.subscriptions: list[EthSubscription[Any]] = []
        self.subscriptions_by_id: dict[HexStr, EthSubscription[Any]] = {}
        self.subscriptions_by_label: dict[str, EthSubscription[Any]] = {}

    def __len__(self) -> int:
        return len(self.subscriptions)

    def __iter__(self) -> Iterator[EthSubscription[Any]]:
        return iter(self.subscriptions)

    def add_subscription(self, subscription: EthSubscription[Any]) -> None:
        pass

    def remove_subscription(self, subscription: EthSubscription[Any]) -> None:
        pass

    def get_by_id(self, sub_id: HexStr) -> EthSubscription[Any]:
        pass

    def get_by_label(self, label: str) -> EthSubscription[Any]:
        pass

    @property
    def handler_subscriptions(self) -> list[EthSubscription[Any]]:
        pass

    def get_handler_subscription_by_id(
        self, sub_id: HexStr
    ) -> EthSubscription[Any] | None:
        pass
