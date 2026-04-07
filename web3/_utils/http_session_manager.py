import asyncio
from concurrent.futures import (
    ThreadPoolExecutor,
)
import logging
import os
import threading
import time
from typing import (
    Any,
)

from aiohttp import (
    ClientResponse,
    ClientSession,
    ClientTimeout,
    TCPConnector,
)
from eth_typing import (
    URI,
)
import requests

from web3._utils.async_caching import (
    async_lock,
)
from web3._utils.caching import (
    generate_cache_key,
)
from web3._utils.http import (
    DEFAULT_HTTP_TIMEOUT,
)
from web3.exceptions import (
    TimeExhausted,
)
from web3.utils.caching import (
    SimpleCache,
)


class HTTPSessionManager:
    logger = logging.getLogger("web3._utils.http_session_manager.HTTPSessionManager")
    _lock: threading.Lock = threading.Lock()

    def __init__(
        self,
        cache_size: int = 100,
        session_pool_max_workers: int = 5,
        explicit_session: requests.Session | None = None,
    ) -> None:
        self.session_cache = SimpleCache(cache_size)
        self.session_pool = ThreadPoolExecutor(max_workers=session_pool_max_workers)
        self._explicit_session = explicit_session

    @staticmethod
    def get_default_http_endpoint() -> URI:
        pass

    def cache_and_return_session(
        self,
        endpoint_uri: URI,
        session: requests.Session = None,
        request_timeout: float | None = None,
    ) -> requests.Session:
        # If an explicit session was provided at init time, always use it
        # regardless of which thread is making the request
        pass

    def get_response_from_get_request(
        self, endpoint_uri: URI, *args: Any, **kwargs: Any
    ) -> requests.Response:
        pass

    def json_make_get_request(
        self, endpoint_uri: URI, *args: Any, **kwargs: Any
    ) -> dict[str, Any]:
        pass

    def get_response_from_post_request(
        self, endpoint_uri: URI, *args: Any, **kwargs: Any
    ) -> requests.Response:
        pass

    def json_make_post_request(
        self, endpoint_uri: URI, *args: Any, **kwargs: Any
    ) -> dict[str, Any]:
        pass

    def make_post_request(
        self, endpoint_uri: URI, data: bytes | dict[str, Any], **kwargs: Any
    ) -> bytes:
        pass

    @staticmethod
    def _handle_streaming_response(
        response: requests.Response, start: float, timeout: float
    ) -> bytes:
        pass

    def _close_evicted_sessions(self, evicted_sessions: list[requests.Session]) -> None:
        pass

    # -- async -- #

    async def async_cache_and_return_session(
        self,
        endpoint_uri: URI,
        session: ClientSession | None = None,
        request_timeout: ClientTimeout | None = None,
    ) -> ClientSession:
        # cache key should have a unique thread identifier
        pass

    async def async_get_response_from_get_request(
        self, endpoint_uri: URI, *args: Any, **kwargs: Any
    ) -> ClientResponse:
        pass

    async def async_json_make_get_request(
        self, endpoint_uri: URI, *args: Any, **kwargs: Any
    ) -> dict[str, Any]:
        pass

    async def async_get_response_from_post_request(
        self, endpoint_uri: URI, *args: Any, **kwargs: Any
    ) -> ClientResponse:
        pass

    async def async_json_make_post_request(
        self, endpoint_uri: URI, *args: Any, **kwargs: Any
    ) -> dict[str, Any]:
        pass

    async def async_make_post_request(
        self, endpoint_uri: URI, data: bytes | dict[str, Any], **kwargs: Any
    ) -> bytes:
        pass

    async def _async_close_evicted_sessions(
        self, timeout: float, evicted_sessions: list[ClientSession]
    ) -> None:
        pass
