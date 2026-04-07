from web3._utils.rpc_abi import (
    RPC,
)
from web3.module import (
    Module,
)


class Testing(Module):
    def timeTravel(self, timestamp: int) -> None:
        pass

    def mine(self, num_blocks: int = 1) -> None:
        pass

    def snapshot(self) -> int:
        pass

    def reset(self) -> None:
        pass

    def revert(self, snapshot_idx: int | None = None) -> None:
        pass
