import inspect
from io import (
    UnsupportedOperation,
)
from typing import (
    TYPE_CHECKING,
    Any,
    Sequence,
    Union,
)

from web3.exceptions import (
    Web3AttributeError,
    Web3ValidationError,
)
from web3.module import (
    Module,
)

if TYPE_CHECKING:
    from web3.main import BaseWeb3  # noqa: F401


def _validate_init_params_and_return_if_found(module_class: Any) -> list[str]:
    pass


def attach_modules(
    parent_module: Union["BaseWeb3", "Module"],
    module_definitions: dict[str, Any],
    w3: Union["BaseWeb3", "Module"] | None = None,
) -> None:
    pass
