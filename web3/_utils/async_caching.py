import asyncio
from concurrent.futures import (
    ThreadPoolExecutor,
)
import contextlib
import threading
from typing import (
    AsyncGenerator,
)


@contextlib.asynccontextmanager
async def async_lock(
    thread_pool: ThreadPoolExecutor, lock: threading.Lock
) -> AsyncGenerator[None, None]:
    pass
