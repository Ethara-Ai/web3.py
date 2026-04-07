from types import (
    TracebackType,
)
from typing import (
    TYPE_CHECKING,
    Any,
    Callable,
    Coroutine,
    Generic,
    Union,
    cast,
)
import warnings

from web3._utils.compat import (
    Self,
)
from web3.exceptions import (
    Web3ValueError,
)
from web3.types import (
    TFunc,
    TReturn,
)

if TYPE_CHECKING:
    from web3 import (  # noqa: F401
        AsyncWeb3,
        Web3,
    )
    from web3.contract.async_contract import (
        AsyncContractFunction,
    )
    from web3.contract.contract import (
        ContractFunction,
    )
    from web3.method import (  # noqa: F401
        Method,
    )
    from web3.providers import (  # noqa: F401
        PersistentConnectionProvider,
    )
    from web3.providers.async_base import (  # noqa: F401
        AsyncJSONBaseProvider,
    )
    from web3.providers.base import (  # noqa: F401
        JSONBaseProvider,
    )
    from web3.types import (  # noqa: F401
        RPCEndpoint,
        RPCResponse,
    )


BATCH_REQUEST_ID = "batch_request"  # for use as the cache key for batch requests

BatchRequestInformation = tuple[tuple["RPCEndpoint", Any], tuple[Any, ...]]
RPC_METHODS_UNSUPPORTED_DURING_BATCH = {
    "eth_subscribe",
    "eth_unsubscribe",
    "eth_sendRawTransaction",
    "eth_sendTransaction",
    "eth_signTransaction",
    "eth_sign",
    "eth_signTypedData",
}


class RequestBatcher(Generic[TFunc]):
    def __init__(self, web3: Union["AsyncWeb3[Any]", "Web3"]) -> None:
        self.web3 = web3
        self._requests_info: list[BatchRequestInformation] = []
        self._async_requests_info: list[
            Coroutine[Any, Any, BatchRequestInformation]
        ] = []
        self._initialize_batching()

    @property
    def _provider(self) -> Union["JSONBaseProvider", "AsyncJSONBaseProvider"]:
        pass

    def _validate_is_batching(self) -> None:
        pass

    def _initialize_batching(self) -> None:
        pass

    def _end_batching(self) -> None:
        pass

    def add(self, batch_payload: TReturn) -> None:
        pass

    def add_mapping(
        self,
        batch_payload: dict[
            Union[
                "Method[Callable[..., Any]]",
                Callable[..., Any],
                "ContractFunction",
                "AsyncContractFunction",
            ],
            list[Any],
        ],
    ) -> None:
        pass

    def execute(self) -> list["RPCResponse"]:
        pass

    def clear(self) -> None:
        pass

    def cancel(self) -> None:
        pass

    # -- context manager -- #

    def __enter__(self) -> Self:
        self._initialize_batching()
        return self

    def __exit__(
        self,
        exc_type: type[BaseException],
        exc_val: BaseException,
        exc_tb: TracebackType,
    ) -> None:
        self._end_batching()

    # -- async -- #

    async def async_execute(self) -> list["RPCResponse"]:
        pass

    # -- async context manager -- #

    async def __aenter__(self) -> Self:
        self._initialize_batching()
        return self

    async def __aexit__(
        self,
        exc_type: type[BaseException],
        exc_val: BaseException,
        exc_tb: TracebackType,
    ) -> None:
        self._end_batching()


def sort_batch_response_by_response_ids(
    responses: list["RPCResponse"],
) -> list["RPCResponse"]:
    pass
