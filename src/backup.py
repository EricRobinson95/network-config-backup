"""Fetch and persist running configuration backups."""

from __future__ import annotations

from datetime import datetime, timezone
from pathlib import Path

from .connection import connect_device
from .inventory import Device


def backup_running_config(device: Device, output_dir: Path, password: str | None = None) -> Path:
    output_dir.mkdir(parents=True, exist_ok=True)
    timestamp = datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%SZ")
    safe_name = "".join(c if c.isalnum() or c in "-_" else "_" for c in device.name)
    dest = output_dir / f"{safe_name}_{timestamp}.cfg"

    with connect_device(device, password=password) as conn:
        config = conn.send_command("show running-config")

    dest.write_text(config.rstrip() + "\n", encoding="utf-8")
    return dest