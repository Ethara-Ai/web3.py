import sys

import pywintypes  # noqa: E402
import win32file  # noqa: E402

if sys.platform != "win32":
    raise ImportError("This module should not be imported on non `win32` platforms")


class NamedPipe:
    def __init__(self, ipc_path: str) -> None:
        try:
            self.handle = win32file.CreateFile(
                ipc_path,
                win32file.GENERIC_READ | win32file.GENERIC_WRITE,
                0,
                None,
                win32file.OPEN_EXISTING,
                0,
                None,
            )
        except pywintypes.error as err:
            raise OSError(err)

    def recv(self, max_length: int) -> str:
        pass

    def sendall(self, data: str) -> tuple[int, int]:
        pass

    def close(self) -> None:
        pass
