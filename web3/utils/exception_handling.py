from typing import (
    Any,
)

from eth_abi import (
    abi,
)
from eth_typing import (
    URI,
)
import requests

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
    CcipUrlValidator,
    validate_ccip_url_host,
    validate_ccip_url_scheme,
)


def handle_offchain_lookup(
    offchain_lookup_payload: dict[str, Any],
    transaction: TxParams,
    allow_http: bool = False,
    url_validator: CcipUrlValidator | None = None,
) -> bytes:
    pass
