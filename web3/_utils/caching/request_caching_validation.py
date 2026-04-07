import time
from typing import (
    TYPE_CHECKING,
    Any,
    Sequence,
    TypeVar,
)

from web3.types import (
    RPCEndpoint,
)
from web3.utils import (
    RequestCacheValidationThreshold,
)

if TYPE_CHECKING:
    from web3.providers import (  # noqa: F401
        AsyncBaseProvider,
        BaseProvider,
        PersistentConnectionProvider,
    )

UNCACHEABLE_BLOCK_IDS = {"finalized", "safe", "latest", "pending"}

ASYNC_PROVIDER_TYPE = TypeVar("ASYNC_PROVIDER_TYPE", bound="AsyncBaseProvider")
SYNC_PROVIDER_TYPE = TypeVar("SYNC_PROVIDER_TYPE", bound="BaseProvider")


def _error_log(
    provider: ASYNC_PROVIDER_TYPE | SYNC_PROVIDER_TYPE, e: Exception
) -> None:
    pass


def always_cache_request(*_args: Any, **_kwargs: Any) -> bool:
    pass


def is_beyond_validation_threshold(
    provider: SYNC_PROVIDER_TYPE,
    blocknum: int = None,
    block_timestamp: int = None,
) -> bool:
    pass


def validate_from_block_id_in_params(
    provider: SYNC_PROVIDER_TYPE,
    params: Sequence[Any],
    _result: dict[str, Any],
) -> bool:
    pass


def validate_from_blocknum_in_result(
    provider: SYNC_PROVIDER_TYPE,
    _params: Sequence[Any],
    result: dict[str, Any],
) -> bool:
    pass


def validate_from_blockhash_in_params(
    provider: SYNC_PROVIDER_TYPE,
    params: Sequence[Any],
    _result: dict[str, Any],
) -> bool:
    pass


# -- async -- #


async def async_is_beyond_validation_threshold(
    provider: ASYNC_PROVIDER_TYPE,
    blocknum: int = None,
    block_timestamp: int = None,
) -> bool:
    pass


async def async_validate_from_block_id_in_params(
    provider: ASYNC_PROVIDER_TYPE,
    params: Sequence[Any],
    _result: dict[str, Any],
) -> bool:
    pass


async def async_validate_from_blocknum_in_result(
    provider: ASYNC_PROVIDER_TYPE,
    _params: Sequence[Any],
    result: dict[str, Any],
) -> bool:
    pass


async def async_validate_from_blockhash_in_params(
    provider: ASYNC_PROVIDER_TYPE, params: Sequence[Any], _result: dict[str, Any]
) -> bool:
    pass
