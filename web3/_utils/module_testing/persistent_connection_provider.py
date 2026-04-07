import pytest
import asyncio
from dataclasses import (
    dataclass,
)
from typing import (
    TYPE_CHECKING,
    Any,
    Generator,
    Sequence,
    cast,
)

from eth_typing import (
    ChecksumAddress,
    HexStr,
)
from eth_utils import (
    is_hexstr,
)
from hexbytes import (
    HexBytes,
)

from web3 import (
    AsyncWeb3,
    PersistentConnectionProvider,
)
from web3.beacon import (
    AsyncBeacon,
)
from web3.datastructures import (
    AttributeDict,
)
from web3.middleware import (
    ExtraDataToPOAMiddleware,
)
from web3.types import (
    BlockData,
    FormattedEthSubscriptionResponse,
    LogReceipt,
    Nonce,
    RPCEndpoint,
    TopicFilter,
    TxData,
    Wei,
)
from web3.utils import (
    EthSubscription,
)
from web3.utils.subscriptions import (
    LogsSubscription,
    LogsSubscriptionContext,
    NewHeadsSubscription,
    NewHeadsSubscriptionContext,
    PendingTxSubscription,
    PendingTxSubscriptionContext,
)

if TYPE_CHECKING:
    from web3.contract.async_contract import (
        AsyncContract,
        AsyncContractFunction,
    )
    from web3.providers.persistent.subscription_manager import (
        SubscriptionContainer,
    )


# LogIndexedAndNotIndexed event args
INDEXED_ADDR = "0xdEad000000000000000000000000000000000000"
INDEXED_UINT256 = 1337
NON_INDEXED_ADDR = "0xbeeF000000000000000000000000000000000000"
NON_INDEXED_UINT256 = 1999
NON_INDEXED_STRING = "test logs subscriptions"

SOME_BLOCK_KEYS = [
    "number",
    "hash",
    "parentHash",
    "transactionsRoot",
    "stateRoot",
    "receiptsRoot",
    "gasLimit",
    "gasUsed",
    "timestamp",
    "baseFeePerGas",
    "withdrawalsRoot",
]


@dataclass
class SubscriptionHandlerTest:
    passed: bool = False


async def new_heads_handler(
    handler_context: NewHeadsSubscriptionContext,
) -> None:
    pass


async def pending_tx_handler(
    handler_context: PendingTxSubscriptionContext,
) -> None:
    pass


async def logs_handler(
    handler_context: LogsSubscriptionContext,
) -> None:
    pass


async def idle_handler(
    _handler_context: Any,
) -> None:
    pass


async def emit_contract_event(
    async_w3: "AsyncWeb3[Any]",
    acct: ChecksumAddress,
    contract_function: "AsyncContractFunction",
    args: Any = (),
    delay: float = 0.25,
) -> None:
    pass


async def log_indexed_and_non_indexed_args_task(
    async_w3: "AsyncWeb3[Any]",
    async_emitter_contract: "AsyncContract",
    acct: ChecksumAddress,
    delay: float = 0.1,
) -> "asyncio.Task[None]":
    pass


def assert_no_subscriptions_left(sub_container: "SubscriptionContainer") -> None:
    pass


async def clean_up_task(task: "asyncio.Task[Any]") -> None:
    pass


class PersistentConnectionProviderTest:
    @pytest.fixture(autouse=True)
    def clear_caches(self, async_w3: "AsyncWeb3[Any]") -> Generator[None, None, None]:
        pass

    @staticmethod
    async def seed_transactions_to_geth(
        async_w3: "AsyncWeb3[Any]",
        acct: ChecksumAddress,
        num_txs: int = 1,
        delay: float = 0.1,
    ) -> None:
        pass

    @pytest.mark.asyncio
    @pytest.mark.parametrize(
        "subscription_params,ws_subscription_response,expected_formatted_result",
        (
            (
                ("syncing",),
                {
                    "jsonrpc": "2.0",
                    "method": "eth_subscription",
                    "params": {
                        "subscription": "THIS_WILL_BE_REPLACED_IN_THE_TEST",
                        "result": False,
                    },
                },
                False,
            ),
            (
                ("syncing",),
                {
                    "jsonrpc": "2.0",
                    "method": "eth_subscription",
                    "params": {
                        "subscription": "THIS_WILL_BE_REPLACED_IN_THE_TEST",
                        "result": {
                            "isSyncing": True,
                            "startingBlock": "0x0",
                            "currentBlock": "0x4346fe",
                            "highestBlock": "0x434806",
                        },
                    },
                },
                AttributeDict(
                    {
                        "isSyncing": True,
                        "startingBlock": 0,
                        "currentBlock": 4409086,
                        "highestBlock": 4409350,
                    }
                ),
            ),
        ),
        ids=[
            "syncing-False",
            "syncing-True",
        ],
    )
    async def test_async_eth_subscribe_syncing_mocked(
        self,
        async_w3: "AsyncWeb3[Any]",
        subscription_params: tuple[Any, ...],
        ws_subscription_response: dict[str, Any],
        expected_formatted_result: Any,
    ) -> None:
        pass

    @pytest.mark.asyncio
    async def test_async_eth_subscribe_new_heads(
        self, async_w3: "AsyncWeb3[Any]"
    ) -> None:
        pass

    @pytest.mark.asyncio
    async def test_async_eth_subscribe_creates_and_handles_new_heads_subscription_type(
        self,
        async_w3: "AsyncWeb3[Any]",
    ) -> None:
        pass

    @pytest.mark.asyncio
    async def test_async_eth_subscribe_process_pending_tx_true(
        self,
        async_w3: "AsyncWeb3[Any]",
    ) -> None:
        pass

    @pytest.mark.asyncio
    async def test_async_eth_subscribe_and_process_pending_tx_false(
        self,
        async_w3: "AsyncWeb3[Any]",
    ) -> None:
        pass

    @pytest.mark.asyncio
    async def test_async_eth_subscribe_creates_and_handles_pending_tx_subscription_type(
        self,
        async_w3: "AsyncWeb3[Any]",
    ) -> None:
        pass

    @pytest.mark.asyncio
    async def test_async_eth_subscribe_and_process_logs(
        self, async_w3: "AsyncWeb3[Any]", async_emitter_contract: "AsyncContract"
    ) -> None:
        pass

    @pytest.mark.asyncio
    async def test_async_eth_subscribe_creates_and_handles_logs_subscription_type(
        self,
        async_w3: "AsyncWeb3[Any]",
        async_emitter_contract: "AsyncContract",
    ) -> None:
        pass

    @pytest.mark.asyncio
    @pytest.mark.parametrize(
        "topics",
        [
            pytest.param(
                [
                    HexStr(
                        "0x1234567890abcdef1234567890abcdef1234567890abcdef1234567890abcdef"  # noqa: E501
                    )
                ],
                id="Single specific topic at position 0",
            ),
            pytest.param(
                [
                    None,
                    HexStr(
                        "0xabcdef1234567890abcdef1234567890abcdef1234567890abcdef1234567890"  # noqa: E501
                    ),
                ],
                id="Wildcard at position 0, specific topic at position 1",
            ),
            pytest.param(
                [
                    [
                        HexStr(
                            "0x1111111111111111111111111111111111111111111111111111111111111111"  # noqa: E501
                        ),
                        HexStr(
                            "0x2222222222222222222222222222222222222222222222222222222222222222"  # noqa: E501
                        ),
                    ]
                ],
                id="OR pattern: topic A or B at position 0",
            ),
            pytest.param(
                [
                    [
                        HexStr(
                            "0xaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"  # noqa: E501
                        ),
                        HexStr(
                            "0xbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb"  # noqa: E501
                        ),
                    ],
                    HexStr(
                        "0xcccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccccc"  # noqa: E501
                    ),
                ],
                id="Complex: (A or B) at position 0 AND C at position 1",
            ),
            pytest.param(
                [
                    HexBytes(
                        "0x1234567890abcdef1234567890abcdef1234567890abcdef1234567890abcdef"  # noqa: E501
                    )
                ],
                id="Single specific topic at position 0 with HexBytes",
            ),
            pytest.param(
                [
                    [
                        HexBytes(
                            "0xaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa"  # noqa: E501
                        ),
                        HexStr(
                            "0xbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbbb"  # noqa: E501
                        ),
                        b"\xcc" * 32,
                    ]
                ],
                id="OR pattern with mixed HexBytes, HexStr, and bytes at position 0",
            ),
        ],
    )
    async def test_async_logs_subscription_with_and_or_topic_patterns(
        self,
        async_w3: "AsyncWeb3[Any]",
        async_emitter_contract: "AsyncContract",
        topics: Sequence[TopicFilter],
    ) -> None:
        """Test that LogsSubscription properly handles AND/OR topic patterns."""
        pass

    @pytest.mark.asyncio
    async def test_async_extradata_poa_middleware_on_eth_subscription(
        self,
        async_w3: "AsyncWeb3[Any]",
    ) -> None:
        pass

    @pytest.mark.asyncio
    async def test_asyncio_gather_for_multiple_requests_matches_the_responses(
        self,
        async_w3: "AsyncWeb3[Any]",
    ) -> None:
        pass

    @pytest.mark.asyncio
    async def test_async_public_socket_api(self, async_w3: "AsyncWeb3[Any]") -> None:
        # clear all caches and queues
        pass

    @pytest.mark.asyncio
    async def test_async_subscription_manager_subscribes_to_many_subscriptions(
        self, async_w3: "AsyncWeb3[Any]", async_emitter_contract: "AsyncContract"
    ) -> None:
        pass

    @pytest.mark.asyncio
    async def test_subscription_handler_context(
        self, async_w3: "AsyncWeb3[Any]"
    ) -> None:
        pass

    @pytest.mark.asyncio
    async def test_subscriptions_with_handler_and_without(
        self, async_w3: "AsyncWeb3[Any]"
    ) -> None:
        pass

    @pytest.mark.asyncio
    async def test_handle_subscriptions_breaks_on_unsubscribe(
        self,
        async_w3: "AsyncWeb3[Any]",
    ) -> None:
        pass

    @pytest.mark.asyncio
    async def test_run_forever_starts_with_0_subs_and_runs_until_task_cancelled(
        self, async_w3: "AsyncWeb3[Any]"
    ) -> None:
        pass
