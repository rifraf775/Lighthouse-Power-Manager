"""Local configuration only; no hardware I/O."""
import json
import re
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Station:
    name: str
    mac: str
    id: bytes


def parse_stations(data):
    if not isinstance(data, dict) or set(data) != {"stations"}:
        raise ValueError("Config must contain exactly the 'stations' key.")
    entries = data["stations"]
    if not isinstance(entries, list) or not 1 <= len(entries) <= 2:
        raise ValueError("Configure one or two owned Lighthouse 1.0 stations.")
    stations = []
    for entry in entries:
        if not isinstance(entry, dict) or set(entry) != {"name", "mac", "id"}:
            raise ValueError("Each station needs name, mac and id.")
        name, mac, raw = (entry[k] for k in ("name", "mac", "id"))
        if not all(isinstance(v, str) for v in (name, mac, raw)):
            raise ValueError("Station fields must be strings.")
        name, mac = name.strip(), mac.strip().upper()
        if not name or len(name) > 64 or not name.isprintable():
            raise ValueError("Invalid station name.")
        if not re.fullmatch(r"(?:[0-9A-F]{2}:){5}[0-9A-F]{2}", mac):
            raise ValueError("Use the station's real BLE MAC (AA:BB:CC:DD:EE:FF format).")
        if mac in {"00:00:00:00:00:00", "FF:FF:FF:FF:FF:FF"}:
            raise ValueError("Placeholder or broadcast address is not allowed.")
        if not re.fullmatch(r"(?:[0-9A-Fa-f]{2} ){3}[0-9A-Fa-f]{2}", raw.strip()):
            raise ValueError("ID must be four command-order bytes separated by spaces.")
        ident = bytes.fromhex(raw)
        if ident in {bytes(4), b"\xff"*4}:
            raise ValueError("Placeholder/default BSID is not allowed.")
        if any(s.name.casefold() == name.casefold() or s.mac == mac or s.id == ident for s in stations):
            raise ValueError("Duplicate name, BLE address or station ID.")
        stations.append(Station(name, mac, ident))
    return tuple(stations)


def load_stations(path: Path):
    with path.open(encoding="utf-8-sig") as f:
        return parse_stations(json.load(f))


def serial_to_id(serial: str) -> str:
    """Convert a confirmed eight-hex-digit Lighthouse 1.0 ID to LE packet bytes."""
    serial = serial.strip().upper().removeprefix("LHB-")
    if not re.fullmatch(r"[0-9A-F]{8}", serial):
        raise ValueError("Expected a confirmed Lighthouse 1.0 ID: eight hex digits.")
    return bytes.fromhex(serial)[::-1].hex(" ").upper()
