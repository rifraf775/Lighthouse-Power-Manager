import asyncio
import json
import logging
import tempfile
import sys
import types
from unittest.mock import patch
import unittest
from pathlib import Path
from configuration import parse_stations, load_stations, serial_to_id
from manager import (PowerManager, State, build_command, acknowledged, main,
                     WAKE_TIMER, REFRESH_INTERVAL, RETRY_INTERVAL, send_command, UUID)

# Synthetic, locally administered addresses; never used in real BLE I/O.
DATA = {"stations": [
    {"name": "A", "mac": "02:00:00:00:00:01", "id": "04 03 02 01"},
    {"name": "B", "mac": "02:00:00:00:00:02", "id": "08 07 06 05"},
]}
STATIONS = parse_stations(DATA)
logging.disable(logging.CRITICAL)


class ConfigTests(unittest.TestCase):
    def test_valid(self):
        self.assertEqual(STATIONS[0].id, bytes.fromhex("04 03 02 01"))

    def test_individual_id(self):
        self.assertEqual(serial_to_id("LHB-01020304"), "04 03 02 01")

    def test_placeholder_rejected(self):
        with self.assertRaises(ValueError):
            load_stations(Path(__file__).resolve().parents[1] / "config.example.json")

    def test_duplicate_address_rejected(self):
        d = json.loads(json.dumps(DATA))
        d["stations"][1]["mac"] = d["stations"][0]["mac"]
        with self.assertRaises(ValueError):
            parse_stations(d)

    def test_duplicate_id_rejected(self):
        d = json.loads(json.dumps(DATA))
        d["stations"][1]["id"] = d["stations"][0]["id"]
        with self.assertRaises(ValueError):
            parse_stations(d)

    def test_default_id_rejected(self):
        d = json.loads(json.dumps(DATA))
        d["stations"][0]["id"] = "FF FF FF FF"
        with self.assertRaises(ValueError):
            parse_stations(d)

    def test_invalid_type_rejected(self):
        with self.assertRaises(ValueError):
            parse_stations({"stations": [{"name": 42, "mac": "", "id": ""}]})

    def test_check_no_runtime(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp) / "config.json"
            path.write_text(json.dumps(DATA))
            self.assertEqual(main(["--check", "--config", str(path)]), 0)

    def test_missing_config(self):
        with tempfile.TemporaryDirectory() as tmp:
            self.assertEqual(main(["--check", "--config", str(Path(tmp)/"missing.json")]), 2)


class ProtocolTests(unittest.TestCase):
    def test_wake(self):
        self.assertEqual(build_command(STATIONS[0], True),
                         bytes.fromhex("12 02 01 2c 04 03 02 01") + bytes(12))

    def test_sleep(self):
        self.assertEqual(build_command(STATIONS[1], False),
                         bytes.fromhex("12 01 00 00 08 07 06 05") + bytes(12))

    def test_ack_validation(self):
        self.assertTrue(acknowledged(bytes.fromhex("00 12 01 2c"), True))
        self.assertTrue(acknowledged(bytes.fromhex("00 12 00 3c"), False))
        self.assertFalse(acknowledged(bytes.fromhex("00 12 00 3c"), True))
        self.assertFalse(acknowledged(bytes.fromhex("01 12 01 2c"), True))
        self.assertFalse(acknowledged(b"\x00", False))


class EngineTests(unittest.IsolatedAsyncioTestCase):
    def setUp(self):
        self.active = False
        self.now = 0
        self.calls = []
        self.fail = set()
        self.manager = PowerManager(STATIONS, lambda: self.active, self.send, lambda: self.now)

    async def send(self, station, active):
        self.calls.append((station.name, active))
        return station.name not in self.fail

    async def test_idle_once_then_shutdown_skips(self):
        await self.manager.step()
        await self.manager.step()
        await self.manager.shutdown()
        self.assertEqual(self.calls, [("A", False), ("B", False)])

    async def test_full_cycle(self):
        await self.manager.step()
        self.active = True
        await self.manager.step()
        self.now = REFRESH_INTERVAL - 1
        await self.manager.step()
        self.assertEqual(len(self.calls), 4)
        self.now += 1
        await self.manager.step()
        self.active = False
        await self.manager.step()
        self.assertEqual(self.calls, [("A", False), ("B", False),
             ("A", True), ("B", True), ("A", True), ("B", True), ("A", False), ("B", False)])
        self.assertTrue(all(s.state is State.SLEEP for s in self.manager.status.values()))

    async def test_start_while_vr_running(self):
        self.active = True
        await self.manager.step()
        self.assertEqual(self.calls, [("A", True), ("B", True)])

    async def test_failed_b_retries_without_resending_a(self):
        self.active = True
        self.fail.add("B")
        await self.manager.step()
        self.now = RETRY_INTERVAL - 1
        await self.manager.step()
        self.assertEqual(len(self.calls), 2)
        self.now += 1
        self.fail.clear()
        await self.manager.step()
        self.assertEqual(self.calls, [("A", True), ("B", True), ("B", True)])
        self.assertIs(self.manager.status["B"].state, State.AWAKE)

    async def test_failure_on_first_does_not_block_second(self):
        self.active = True
        self.fail.add("A")
        await self.manager.step()
        self.assertIs(self.manager.status["A"].state, State.ERROR)
        self.assertIs(self.manager.status["B"].state, State.AWAKE)

    async def test_sleep_retries_after_failure(self):
        self.fail.add("A")
        await self.manager.step()
        self.fail.clear()
        self.now = RETRY_INTERVAL
        await self.manager.step()
        self.assertEqual(self.calls, [("A", False), ("B", False), ("A", False)])

    async def test_active_shutdown_sends_nothing(self):
        self.active = True
        await self.manager.step()
        await self.manager.shutdown()
        self.assertEqual(self.calls, [("A", True), ("B", True)])

    async def test_unknown_detection_suppresses_writes(self):
        self.active = None
        await self.manager.step()
        await self.manager.shutdown()
        self.assertEqual(self.calls, [])

    async def test_stop_during_wake(self):
        self.active = True
        async def send(station, active):
            self.calls.append((station.name, active))
            self.active = False
            return True
        self.manager.send = send
        await self.manager.step()
        self.assertEqual(self.calls, [("A", True)])
        await self.manager.step()
        self.assertEqual(self.calls, [("A", True), ("A", False), ("B", False)])

    async def test_cancelled_write_leaves_unknown(self):
        async def interrupted(*_):
            raise asyncio.CancelledError
        self.manager.send = interrupted
        with self.assertRaises(asyncio.CancelledError):
            await self.manager.step()
        self.assertIs(self.manager.status["A"].state, State.UNKNOWN)
        self.manager.send = self.send
        await self.manager.shutdown()
        self.assertEqual(self.calls, [("A", False), ("B", False)])

    
class TransportTests(unittest.IsolatedAsyncioTestCase):
    async def test_mock_gatt_transaction(self):
        events = []
        class Client:
            def __init__(self, mac, **kwargs):
                events.append(("connect", mac, kwargs))
            async def __aenter__(self):
                return self
            async def __aexit__(self, *exc):
                events.append(("disconnect",))
            async def write_gatt_char(self, uuid, data, response):
                events.append(("write", uuid, data, response))
            async def read_gatt_char(self, uuid):
                events.append(("read", uuid))
                return bytes.fromhex("00 12 01 2c")
        with patch.dict(sys.modules, {"bleak": types.SimpleNamespace(BleakClient=Client)}):
            self.assertTrue(await send_command(STATIONS[0], True))
        self.assertEqual(events[0][2], {"pair": False, "timeout": 15})
        self.assertEqual(events[1], ("write", UUID, build_command(STATIONS[0], True), True))
        self.assertEqual(events[2:], [("read", UUID), ("disconnect",)])

    async def test_guard_prevents_stale_sleep_after_connect(self):
        writes = []
        class Client:
            def __init__(self, *args, **kwargs):
                pass
            async def __aenter__(self):
                return self
            async def __aexit__(self, *exc):
                pass
            async def write_gatt_char(self, *args, **kwargs):
                writes.append(args)
        with patch.dict(sys.modules, {"bleak": types.SimpleNamespace(BleakClient=Client)}):
            self.assertFalse(await send_command(STATIONS[0], False, guard=lambda: True))
        self.assertEqual(writes, [])

    async def test_mock_connection_failure(self):
        class Client:
            def __init__(self, *args, **kwargs):
                raise OSError("device unavailable")
        with patch.dict(sys.modules, {"bleak": types.SimpleNamespace(BleakClient=Client)}):
            self.assertFalse(await send_command(STATIONS[0], True))

if __name__ == "__main__":
    unittest.main()
