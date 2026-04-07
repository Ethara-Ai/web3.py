from typing import (
    Any,
    NoReturn,
)

from eth_account import (
    Account,
)
from eth_typing import (
    Address,
    ChecksumAddress,
    HexStr,
)
from eth_utils import (
    is_checksum_address,
    is_string,
)
from eth_utils.toolz import (
    assoc,
)

from web3._utils.empty import (
    Empty,
    empty,
)
from web3._utils.encoding import (
    to_hex,
)
from web3.exceptions import (
    Web3TypeError,
    Web3ValueError,
)
from web3.module import (
    Module,
)
from web3.types import (
    ENS,
    BlockIdentifier,
    FilterParams,
    GasPriceStrategy,
    StateOverride,
    TxParams,
    Wei,
)


class BaseEth(Module):
    _default_account: ChecksumAddress | Empty = empty
    _default_block: BlockIdentifier = "latest"
    _default_contract_factory: Any = None
    _gas_price_strategy = None

    is_async = False
    account = Account()

    def namereg(self) -> NoReturn:
        raise NotImplementedError()

    def icap_namereg(self) -> NoReturn:
        raise NotImplementedError()

    @property
    def default_block(self) -> BlockIdentifier:
        pass

    @default_block.setter
    def default_block(self, value: BlockIdentifier) -> None:
        pass

    @property
    def default_account(self) -> ChecksumAddress | Empty:
        pass

    @default_account.setter
    def default_account(self, account: ChecksumAddress | Empty) -> None:
        pass

    def send_transaction_munger(self, transaction: TxParams) -> tuple[TxParams]:
        pass

    def generate_gas_price(
        self, transaction_params: TxParams | None = None
    ) -> Wei | None:
        if self._gas_price_strategy:
            return self._gas_price_strategy(self.w3, transaction_params)
        return None

    def set_gas_price_strategy(
        self, gas_price_strategy: GasPriceStrategy | None
    ) -> None:
        pass

    def _eth_call_and_estimate_gas_munger(
        self,
        transaction: TxParams,
        block_identifier: BlockIdentifier | None = None,
        state_override: StateOverride | None = None,
    ) -> (
        tuple[TxParams, BlockIdentifier]
        | tuple[TxParams, BlockIdentifier, StateOverride]
    ):
        # TODO: move to middleware
        pass

    def estimate_gas_munger(
        self,
        transaction: TxParams,
        block_identifier: BlockIdentifier | None = None,
        state_override: StateOverride | None = None,
    ) -> (
        tuple[TxParams, BlockIdentifier]
        | tuple[TxParams, BlockIdentifier, StateOverride]
    ):
        pass

    def get_block_munger(
        self, block_identifier: BlockIdentifier, full_transactions: bool = False
    ) -> tuple[BlockIdentifier, bool]:
        pass

    def block_id_munger(
        self,
        account: Address | ChecksumAddress | ENS,
        block_identifier: BlockIdentifier | None = None,
    ) -> tuple[Address | ChecksumAddress | ENS, BlockIdentifier]:
        pass

    def get_storage_at_munger(
        self,
        account: Address | ChecksumAddress | ENS,
        position: int,
        block_identifier: BlockIdentifier | None = None,
    ) -> tuple[Address | ChecksumAddress | ENS, int, BlockIdentifier]:
        pass

    def call_munger(
        self,
        transaction: TxParams,
        block_identifier: BlockIdentifier | None = None,
        state_override: StateOverride | None = None,
    ) -> (
        tuple[TxParams, BlockIdentifier]
        | tuple[TxParams, BlockIdentifier, StateOverride]
    ):
        pass

    def create_access_list_munger(
        self, transaction: TxParams, block_identifier: BlockIdentifier | None = None
    ) -> tuple[TxParams, BlockIdentifier]:
        # TODO: move to middleware
        pass

    def sign_munger(
        self,
        account: Address | ChecksumAddress | ENS,
        data: int | bytes = None,
        hexstr: HexStr = None,
        text: str = None,
    ) -> tuple[Address | ChecksumAddress | ENS, HexStr]:
        pass

    def filter_munger(
        self,
        filter_params: str | FilterParams | None = None,
        filter_id: HexStr | None = None,
    ) -> list[FilterParams] | list[HexStr] | list[str]:
        pass
