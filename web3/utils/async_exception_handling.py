from typing import (
    Any,
)

from aiohttp import (
    ClientSession,
    ClientTimeout,
)
from eth_abi import (
    abi,
)
from eth_typing import (
    URI,
)

from web3._utils.http import (
    DEFAULT_HTTP_TIMEOUT,
)
from web3._utils.type_conversion import (
    to_bytes_if_hex,
    to_hex_if_bytes,
)
from web3.exceptions import (
    MultipleFailedRequests,
    Web3ValidationError,
)
from web3.types import (
    TxParams,
)
from web3.utils.ccip_url_validation import (
    AsyncCcipUrlValidator,
    async_validate_ccip_url_host,
    validate_ccip_url_scheme,
)


async def async_handle_offchain_lookup(
    offchain_lookup_payload: dict[str, Any],
    transaction: TxParams,
    allow_http: bool = False,
    url_validator: AsyncCcipUrlValidator | None = None,
) -> bytes:
    pass
