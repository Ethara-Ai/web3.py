import asyncio
from collections import (
    OrderedDict,
)
from enum import (
    Enum,
)
import time
from typing import (
    Any,
)


class RequestCacheValidationThreshold(Enum):
    FINALIZED = "finalized"
    SAFE = "safe"


class SimpleCache:
    def __init__(self, size: int = 100):
        self._size = size
        self._data: OrderedDict[str, Any] = OrderedDict()

    def __contains__(self, key: str) -> bool:
        return key in self._data

    def __len__(self) -> int:
        return len(self._data)

    def cache(self, key: str, value: Any) -> tuple[Any, dict[str, Any]]:
        pass

    def get_cache_entry(self, key: str) -> Any | None:
        pass

    def clear(self) -> None:
        pass

    def items(self) -> list[tuple[str, Any]]:
        return list(self._data.items())

    def pop(self, key: str) -> Any | None:
        pass

    def popitem(self, last: bool = True) -> tuple[str, Any]:
        pass

    def is_full(self) -> bool:
        pass

    # -- async utility methods -- #

    async def async_await_and_popitem(
        self, last: bool = True, timeout: float = 10.0
    ) -> tuple[str, Any]:
        pass
