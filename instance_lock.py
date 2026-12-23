"""Per-user Windows file lock; automatically released when the process exits."""
import os
from pathlib import Path


class AlreadyRunning(RuntimeError):
    pass


class InstanceLock:
    def __enter__(self):
        import msvcrt
        root = Path(os.environ["LOCALAPPDATA"]) / "LighthousePM-lock"
        root.mkdir(exist_ok=True)
        self.file = (root / "manager.lock").open("a+b")
        try:
            self.file.seek(0, 2)
            if not self.file.tell():
                self.file.write(b"0")
                self.file.flush()
            self.file.seek(0)
            msvcrt.locking(self.file.fileno(), msvcrt.LK_NBLCK, 1)
        except OSError as error:
            self.file.close()
            raise AlreadyRunning() from error
        return self

    def __exit__(self, *args):
        self.file.close()
