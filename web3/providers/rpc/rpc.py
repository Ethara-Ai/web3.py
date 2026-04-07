import logging
import time
from typing import (
    TYPE_CHECKING,
    Any,
    Iterable,
    cast,
)

from eth_typing import (
    URI,
)
from eth_utils import (
    combomethod,
    to_dict,
)
import requests

from web3._utils.empty import (
    Empty,
    empty,
)
from web3._utils.http import (
    construct_user_agent,
)
from web3.types import (
    RPCEndpoint,
    RPCResponse,
)

from ..._utils.batching import (
    sort_batch_response_by_response_ids,
)
from ..._utils.caching import (
    handle_request_caching,
)
from ..._utils.http_session_manager import (
    HTTPSessionManager,
)
from ..base import (
    JSONBaseProvider,
)
from .utils import (
    ExceptionRetryConfiguration,
    check_if_retry_on_failure,
)

if TYPE_CHECKING:
    from web3.middleware.base import (  # noqa: F401
        Middleware,
    )


class HTTPProvider(JSONBaseProvider):
    logger = logging.getLogger("web3.providers.HTTPProvider")
    endpoint_uri = None
    _request_kwargs = None

    def __init__(
        self,
        endpoint_uri: URI | str | None = None,
        request_kwargs: Any | None = None,
        session: Any | None = None,
        exception_retry_configuration: None
        | (ExceptionRetryConfiguration | Empty) = empty,
        **kwargs: Any,
    ) -> None:
        super().__init__(**kwargs)
        # Pass explicit session to manager so it's used for ALL requests,
        # regardless of which thread makes them
        self._request_session_manager = HTTPSessionManager(explicit_session=session)

        if endpoint_uri is None:
            self.endpoint_uri = (
                self._request_session_manager.get_default_http_endpoint()
            )
        else:
            self.endpoint_uri = URI(endpoint_uri)

        self._request_kwargs = request_kwargs or {}
        self._exception_retry_configuration = exception_retry_configuration

    def __str__(self) -> str:
        return f"RPC connection {self.endpoint_uri}"

    @property
    def exception_retry_configuration(self) -> ExceptionRetryConfiguration:
        pass

    @exception_retry_configuration.setter
    def exception_retry_configuration(
        self, value: ExceptionRetryConfiguration | Empty
    ) -> None:
        pass

    @to_dict
    def get_request_kwargs(self) -> Iterable[tuple[str, Any]]:
        pass

    @combomethod
    def get_request_headers(cls) -> dict[str, str]:
        pass

    def _make_request(self, method: RPCEndpoint, request_data: bytes) -> bytes:
        """
        If exception_retry_configuration is set, retry on failure; otherwise, make
        the request without retrying.
        """
        pass

    @handle_request_caching
    def make_request(self, method: RPCEndpoint, params: Any) -> RPCResponse:
        pass

    def make_batch_request(
        self, batch_requests: list[tuple[RPCEndpoint, Any]]
    ) -> list[RPCResponse] | RPCResponse:
        pass
