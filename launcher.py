"""Console-free entry point for pythonw. Rotates logs and returns real exit codes."""
import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path

import manager

ROOT = Path(__file__).resolve().parent


def main():
    logs = ROOT / "logs"
    logs.mkdir(exist_ok=True)
    handler = RotatingFileHandler(
        logs / "manager.log", maxBytes=2 * 1024 * 1024, backupCount=3, encoding="utf-8")
    logging.basicConfig(level=logging.INFO, handlers=[handler],
                        format="%(asctime)s %(levelname)s %(message)s")
    try:
        return manager.main()
    except Exception:
        logging.getLogger("lighthousepm").exception("Fatal manager error")
        return 1
    finally:
        logging.shutdown()


if __name__ == "__main__":
    raise SystemExit(main())
