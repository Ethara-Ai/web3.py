import inspect
from typing import (
    TYPE_CHECKING,
    Any,
    Union,
    cast,
)

from eth_utils.toolz import (
    merge,
)

from web3.providers.persistent import (
    PersistentConnectionProvider,
)

if TYPE_CHECKING:
    from web3 import (  # noqa: F401
        AsyncWeb3,
        Web3,
    )
    from web3._utils.compat import (  # noqa: F401
        Self,
    )
    from web3.types import (  # noqa: F401
        AsyncMakeRequestFn,
        MakeRequestFn,
        RPCEndpoint,
        RPCRequest,
        RPCResponse,
    )


class RequestMocker:
    """
    Context manager to mock requests made by a web3 instance. This is meant to be used
    via a ``request_mocker`` fixture defined within the appropriate context.

    ************************************************************************************
    Important: When mocking results, it's important to keep in mind the types that
        clients return. For example, what we commonly translate to integers are returned
        as hex strings in the RPC response and should be mocked as such for more
        accurate testing.
    ************************************************************************************


    Example:
    -------

        def test_my_w3(w3, request_mocker):
            assert w3.eth.block_number == 0

            with request_mocker(w3, mock_results={"eth_blockNumber": "0x1"}):
                assert w3.eth.block_number == 1

            assert w3.eth.block_number == 0

    Example with async and a mocked response object:
    -----------------------------------------------

        async def test_my_w3(async_w3, request_mocker):
            def _iter_responses():
                    while True:
                        yield {"error": {"message": "transaction indexing in progress"}}
                        yield {"error": {"message": "transaction indexing in progress"}}
                        yield {"result": {"status": "0x1"}}

            iter_responses = _iter_responses()

            async with request_mocker(
                async_w3,
                mock_responses={
                    "eth_getTransactionReceipt": lambda *_: next(iter_responses)
                },
            ):
                # assert that the first two error responses are handled and the result
                # is eventually returned when present
                assert await w3.eth.get_transaction_receipt("0x1") == "0x1"


    - ``mock_results`` is a dict mapping method names to the desired "result" object of
        the RPC response.
    - ``mock_errors`` is a dict mapping method names to the desired
        "error" object of the RPC response.
    -``mock_responses`` is a dict mapping method names to the entire RPC response
        object. This can be useful if you wish to return an iterator which returns
        different responses on each call to the method.

    If a method name is not present in any of the dicts above, the request is made as
    usual.

    """

    def __init__(
        self,
        w3: Union["AsyncWeb3[Any]", "Web3"],
        mock_results: dict[Union["RPCEndpoint", str], Any] = None,
        mock_errors: dict[Union["RPCEndpoint", str], Any] = None,
        mock_responses: dict[Union["RPCEndpoint", str], Any] = None,
    ):
        self.w3 = w3
        self.mock_results = mock_results or {}
        self.mock_errors = mock_errors or {}
        self.mock_responses = mock_responses or {}
        if isinstance(w3.provider, PersistentConnectionProvider):
            self._send_request = w3.provider.send_request
            self._recv_for_request = w3.provider.recv_for_request
        else:
            self._make_request: Union[
                "AsyncMakeRequestFn", "MakeRequestFn"
            ] = w3.provider.make_request

        self._mock_request_counter = 1

    def _build_request_id(self) -> int:
        pass

    def __enter__(self) -> "Self":
        # mypy error: Cannot assign to a method
        self.w3.provider.make_request = self._mock_request_handler  # type: ignore[method-assign]  # noqa: E501
        # reset request func cache to re-build request_func with mocked make_request
        self.w3.provider._request_func_cache = (None, None)

        return self

    def __exit__(self, exc_type: Any, exc_value: Any, traceback: Any) -> None:
        self.w3.provider.make_request = (  # type: ignore[method-assign]
            self._make_request
        )
        # reset request func cache to re-build request_func with original make_request
        self.w3.provider._request_func_cache = (None, None)

    def _mock_request_handler(
        self, method: "RPCEndpoint", params: Any
    ) -> "RPCResponse":
        pass

    # -- async -- #

    async def __aenter__(self) -> "Self":
        if not isinstance(self.w3.provider, PersistentConnectionProvider):
            # mypy error: Cannot assign to a method
            self.w3.provider.make_request = self._async_mock_request_handler  # type: ignore[method-assign]  # noqa: E501
            # reset request func cache to re-build request_func w/ mocked make_request
            self.w3.provider._request_func_cache = (None, None)
        else:
            self.w3.provider.send_request = self._async_mock_send_handler  # type: ignore[method-assign]  # noqa: E501
            self.w3.provider.recv_for_request = self._async_mock_recv_handler  # type: ignore[method-assign]  # noqa: E501
            self.w3.provider._send_func_cache = (None, None)
            self.w3.provider._recv_func_cache = (None, None)
        return self

    async def __aexit__(self, exc_type: Any, exc_value: Any, traceback: Any) -> None:
        if not isinstance(self.w3.provider, PersistentConnectionProvider):
            # mypy error: Cannot assign to a method
            self.w3.provider.make_request = self._make_request  # type: ignore[method-assign]  # noqa: E501
            # reset request func cache to re-build request_func w/ original make_request
            self.w3.provider._request_func_cache = (None, None)
        else:
            self.w3.provider.send_request = self._send_request  # type: ignore[method-assign]  # noqa: E501
            self.w3.provider.recv_for_request = self._recv_for_request  # type: ignore[method-assign]  # noqa: E501
            self.w3.provider._send_func_cache = (None, None)
            self.w3.provider._recv_func_cache = (None, None)

    async def _async_build_mock_result(
        self, method: "RPCEndpoint", params: Any, request_id: int = None
    ) -> "RPCResponse":
        pass

    async def _async_mock_request_handler(
        self, method: "RPCEndpoint", params: Any
    ) -> "RPCResponse":
        pass

    async def _async_mock_send_handler(
        self, method: "RPCEndpoint", params: Any
    ) -> "RPCRequest":
        pass

    async def _async_mock_recv_handler(
        self, rpc_request: "RPCRequest"
    ) -> "RPCResponse":
        pass

    @staticmethod
    def _create_error_object(error: dict[str, Any]) -> dict[str, Any]:
        pass
