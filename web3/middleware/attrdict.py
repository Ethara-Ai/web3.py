from abc import (
    ABC,
)
from typing import (
    TYPE_CHECKING,
    Any,
    cast,
)

from web3.datastructures import (
    AttributeDict,
)
from web3.middleware.base import (
    Web3Middleware,
)

if TYPE_CHECKING:
    from web3 import (  # noqa: F401
        AsyncWeb3,
        Web3,
    )
    from web3.providers import (  # noqa: F401
        PersistentConnectionProvider,
    )
    from web3.types import (  # noqa: F401
        RPCEndpoint,
        RPCResponse,
    )


def _handle_async_response(response: "RPCResponse") -> "RPCResponse":
    """
    Process the RPC response by converting nested dictionaries into AttributeDict.
    """
    pass


class AttributeDictMiddleware(Web3Middleware, ABC):
    """
    Converts any result which is a dictionary into an `AttributeDict`.

    Note: Accessing `AttributeDict` properties via attribute
        (e.g. my_attribute_dict.property1) will not preserve typing.
    """

    def response_processor(self, method: "RPCEndpoint", response: "RPCResponse") -> Any:
        pass

    # -- async -- #

    async def async_response_processor(
        self, method: "RPCEndpoint", response: "RPCResponse"
    ) -> Any:
        pass


AttributeDictMiddleware = AttributeDictMiddleware
