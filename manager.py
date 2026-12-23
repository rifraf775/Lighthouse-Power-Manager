"""Lighthouse 1.0 power manager. The BLE protocol is preserved from v0.3."""
import argparse
import asyncio
import logging
import sys
import time
from dataclasses import dataclass
from enum import Enum
from pathlib import Path

from configuration import Station, load_stations

VERSION = "0.4 Alpha"
ROOT = Path(__file__).resolve().parent
UUID = "0000cb01-0000-1000-8000-00805f9b34fb"
WAKE_TIMER = 300
REFRESH_INTERVAL = 120
RETRY_INTERVAL = 10
CHECK_INTERVAL = 2
CONNECT_TIMEOUT = 15
TRANSACTION_TIMEOUT = 25
LOG = logging.getLogger("lighthousepm")


class State(Enum):
    UNKNOWN = "UNKNOWN"
    AWAKE = "AWAKE_ACK"
    SLEEP = "SLEEP_ACK"
    ERROR = "ERROR"


@dataclass
class StationStatus:
    state: State = State.UNKNOWN
    next_action: float = 0


def build_command(station: Station, active: bool):
    return (b"\x12\x02" + WAKE_TIMER.to_bytes(2, "big") if active
            else b"\x12\x01\x00\x00") + station.id + bytes(12)


def acknowledged(response, active):
    expected = b"\x00\x12" + (WAKE_TIMER if active else 60).to_bytes(2, "big")
    return bytes(response).startswith(expected)


def steamvr_running():
    import psutil
    try:
        for process in psutil.process_iter(["name"]):
            try:
                if (process.info["name"] or "").lower() == "vrserver.exe":
                    return True
            except (psutil.NoSuchProcess, psutil.AccessDenied):
                continue
        return False
    except (psutil.Error, OSError):
        LOG.exception("SteamVR status unavailable; suppressing commands")
        return None


async def send_command(station, active, guard=None):
    from bleak import BleakClient
    action = "WAKE" if active else "SLEEP"
    try:
        async with asyncio.timeout(TRANSACTION_TIMEOUT):
            async with BleakClient(station.mac, pair=False, timeout=CONNECT_TIMEOUT) as client:
                if guard is not None and guard() != active:
                    LOG.info("%s: session changed during connect; skipped %s", station.name, action)
                    return False
                await client.write_gatt_char(UUID, build_command(station, active), response=True)
                response = await client.read_gatt_char(UUID)
                LOG.info("%s: Response %s", station.name, response[:4].hex(" "))
                if not acknowledged(response, active):
                    LOG.warning("%s: unexpected %s reply", station.name, action)
                    return False
        LOG.info("%s: %s acknowledged (not physical verification)", station.name, action)
        return True
    except Exception as error:
        # Do not include exception text, which can contain device identifiers.
        LOG.warning("%s: %s ERROR - %s", station.name, action, type(error).__name__)
        return False


class PowerManager:
    def __init__(self, stations, detect=steamvr_running, send=None, clock=time.monotonic):
        self.stations = tuple(stations)
        self.detect = detect
        self.send = send if send is not None else (
            lambda station, active: send_command(station, active, guard=self.detect))
        self.clock = clock
        self.previous_state = None
        self.status = {s.name: StationStatus() for s in self.stations}

    def update_state(self, station, state, old=None):
        status = self.status[station.name]
        old = status.state if old is None else old
        if old != state:
            LOG.info("%s: State %s -> %s", station.name, old.value, state.value)
        status.state = state

    async def attempt(self, station, active):
        status = self.status[station.name]
        old = status.state
        status.state = State.UNKNOWN
        # An interrupted or cancelled transaction leaves UNKNOWN intact.
        try:
            success = await self.send(station, active)
        except Exception:
            LOG.exception("%s: command failed", station.name)
            success = False
        now = self.clock()
        if not success:
            self.update_state(station, State.ERROR, old)
            status.next_action = now + RETRY_INTERVAL
        elif active:
            self.update_state(station, State.AWAKE, old)
            status.next_action = now + REFRESH_INTERVAL
        else:
            self.update_state(station, State.SLEEP, old)
            status.next_action = float("inf")

    async def step(self):
        active = self.detect()
        if active is None:
            # Re-evaluate the session when detection returns.
            self.previous_state = None
            return
        if active != self.previous_state:
            LOG.info("SteamVR %s", "STARTED" if active else "STOPPED")
            for status in self.status.values():
                status.next_action = 0
            self.previous_state = active
        # Sequential BLE transactions: adapter compatibility takes priority.
        for station in self.stations:
            if self.detect() != active:
                # A change during I/O must be reconciled, even if a short
                # session has already ended by the next iteration.
                self.previous_state = None
                break
            status = self.status[station.name]
            if not active and status.state is State.SLEEP:
                continue
            if self.clock() < status.next_action:
                continue
            await self.attempt(station, active)

    async def shutdown(self):
        LOG.info("Shutdown initiated")
        for station in self.stations:
            # Only send standby if we can positively observe SteamVR stopped.
            if self.detect() is not False:
                LOG.info("SteamVR active or unknown - no shutdown SLEEP")
                break
            if self.status[station.name].state is not State.SLEEP:
                await self.attempt(station, False)
        LOG.info("Final command states: %s", ", ".join(
            f"{s.name}={self.status[s.name].state.value}" for s in self.stations))
        LOG.info("Shutdown complete")

    async def run(self):
        LOG.info("Lighthouse Power Manager v%s - monitoring SteamVR", VERSION)
        try:
            while True:
                await self.step()
                await asyncio.sleep(CHECK_INTERVAL)
        finally:
            await self.shutdown()


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Validate config only; no BLE I/O")
    parser.add_argument("--config", type=Path, default=ROOT / "config.json")
    args = parser.parse_args(argv)
    try:
        stations = load_stations(args.config)
    except (OSError, ValueError) as error:
        LOG.error("Configuration rejected: %s", error)
        return 2
    if args.check:
        LOG.info("Configuration valid: %d station(s); no BLE commands sent", len(stations))
        return 0
    if sys.platform != "win32":
        LOG.error("Runtime is Windows-only. Use --check and unit tests on Linux.")
        return 2
    # Only import runtime dependencies after config and platform preflight.
    import bleak  # noqa: F401
    import psutil  # noqa: F401
    from instance_lock import InstanceLock, AlreadyRunning
    try:
        with InstanceLock():
            asyncio.run(PowerManager(stations).run())
    except AlreadyRunning:
        LOG.error("Another v0.4 manager instance is already running.")
        return 3
    except KeyboardInterrupt:
        LOG.info("Power Manager stopped")
    return 0


if __name__ == "__main__":
    logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
    sys.exit(main())
