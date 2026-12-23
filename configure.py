"""Manual, local setup wizard and optional advertisement-only BLE discovery."""
import argparse
import asyncio
import json
import sys
from pathlib import Path
from configuration import parse_stations, serial_to_id

ROOT = Path(__file__).resolve().parent


async def scan():
    from bleak import BleakScanner
    print("Scanning advertisements only. No GATT writes or pairing.")
    results = await BleakScanner.discover(timeout=10, return_adv=True)
    for dev, adv in results.values():
        print(f"{dev.address}  {adv.local_name or dev.name or '(unnamed)'}")
    print("Names/addresses do not prove ownership, version, or ID mapping.")


def configure(path):
    if path.exists():
        raise FileExistsError("config.json already exists. Back it up and edit it manually.")
    stations = []
    count = input("How many owned Lighthouse 1.0 stations (1 or 2)? ").strip()
    if count not in {"1", "2"}:
        raise ValueError("Expected 1 or 2.")
    for i in range(int(count)):
        name = input(f"Station {i+1} name: ").strip() or f"Lighthouse {i+1}"
        mac = input("Confirmed BLE MAC: ").strip()
        raw = input("Confirmed ID: 4 command bytes OR LHB- plus 8 hex digits: ").strip()
        if " " not in raw:
            raw = serial_to_id(raw)
        stations.append({"name": name, "mac": mac, "id": raw})
    data = {"stations": stations}
    parse_stations(data)
    print("Check each address and ID against your own v1 hardware; no commands have been sent.")
    for item in stations:
        print(item)
    if input("Save confirmed mapping (type YES)? ").strip() != "YES":
        print("Cancelled.")
        return 1
    with path.open("x", encoding="utf-8") as f:
        json.dump(data, f, indent=2)
        f.write("\n")
    print("Saved local config.json. Next: manager.py --check")
    return 0


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--scan", action="store_true")
    args = parser.parse_args()
    try:
        if args.scan:
            if sys.platform != "win32":
                raise ValueError("BLE discovery for this build is supported on Windows only.")
            asyncio.run(scan())
        else:
            raise SystemExit(configure(ROOT / "config.json"))
    except (OSError, ValueError, EOFError) as error:
        print(error, file=sys.stderr)
        raise SystemExit(2)
