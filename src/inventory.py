"""Load device inventory from CSV."""

from __future__ import annotations

import csv
from dataclasses import dataclass
from pathlib import Path


@dataclass(frozen=True)
class Device:
    name: str
    host: str
    username: str
    device_type: str = "cisco_ios"
    port: int = 22


REQUIRED_COLUMNS = ("name", "host", "username", "device_type")


def load_inventory(path: Path) -> list[Device]:
    if not path.is_file():
        raise FileNotFoundError(f"Inventory file not found: {path}")

    devices: list[Device] = []
    with path.open(newline="", encoding="utf-8") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames:
            raise ValueError(f"Inventory file is empty: {path}")
        missing = [c for c in REQUIRED_COLUMNS if c not in reader.fieldnames]
        if missing:
            raise ValueError(f"Inventory missing columns {missing}: {path}")

        for row in reader:
            name = (row.get("name") or "").strip()
            host = (row.get("host") or "").strip()
            username = (row.get("username") or "").strip()
            if not name or not host or not username:
                continue
            device_type = (row.get("device_type") or "cisco_ios").strip() or "cisco_ios"
            port_raw = (row.get("port") or "22").strip()
            try:
                port = int(port_raw)
            except ValueError as exc:
                raise ValueError(f"Invalid port for device {name}: {port_raw}") from exc
            devices.append(
                Device(
                    name=name,
                    host=host,
                    username=username,
                    device_type=device_type,
                    port=port,
                )
            )

    if not devices:
        raise ValueError(f"No devices found in inventory: {path}")
    return devices