"""
A minimal implementation of the various gevent APIs used within this codebase.
"""

import asyncio
import threading
import time
from types import (
    TracebackType,
)
from typing import (
    Any,
    Callable,
    Generic,
    Literal,
)

from web3.exceptions import (
    Web3ValueError,
)
from web3.types import (
    TReturn,
)


class Timeout(Exception):
    """
    A limited subset of the `gevent.Timeout` context manager.
    """

    seconds = None
    exception = None
    begun_at = None
    is_running = None

    def __init__(
        self,
        seconds: float = None,
        exception: type[BaseException] = None,
        *args: Any,
        **kwargs: Any,
    ) -> None:
        self.seconds = seconds
        self.exception = exception

    def __enter__(self) -> "Timeout":
        self.start()
        return self

    def __exit__(
        self,
        exc_type: type[BaseException],
        exc_val: BaseException,
        exc_tb: TracebackType,
    ) -> Literal[False]:
        return False

    def __str__(self) -> str:
        if self.seconds is None:
            return ""
        return f"{self.seconds} seconds"

    @property
    def expire_at(self) -> int:
        pass

    def start(self) -> None:
        pass

    def check(self) -> None:
        pass

    def cancel(self) -> None:
        pass

    def sleep(self, seconds: float) -> None:
        pass

    async def async_sleep(self, seconds: float) -> None:
        pass


class ThreadWithReturn(threading.Thread, Generic[TReturn]):
    def __init__(
        self,
        target: Callable[..., TReturn] = None,
        args: Any = None,
        kwargs: Any = None,
    ) -> None:
        super().__init__(
            target=target,
            args=args or tuple(),
            kwargs=kwargs or {},
        )
        self.target = target
        self.args = args
        self.kwargs = kwargs

    def run(self) -> None:
        pass

    def get(self, timeout: float = None) -> TReturn:
        self.join(timeout)
        try:
            return self._return
        except AttributeError:
            raise RuntimeError("Something went wrong.  No `_return` property was set")


class TimerClass(threading.Thread):
    def __init__(self, interval: int, callback: Callable[..., Any], *args: Any) -> None:
        threading.Thread.__init__(self)
        self.callback = callback
        self.terminate_event = threading.Event()
        self.interval = interval
        self.args = args

    def run(self) -> None:
        pass

    def stop(self) -> None:
        pass


def spawn(
    target: Callable[..., TReturn],
    *args: Any,
    thread_class: type[ThreadWithReturn[TReturn]] = ThreadWithReturn,
    **kwargs: Any,
) -> ThreadWithReturn[TReturn]:
    pass
