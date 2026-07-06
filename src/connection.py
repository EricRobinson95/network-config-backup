"""SSH session helpers (Netmiko)."""

from __future__ import annotations

import os
from contextlib import contextmanager
from typing import Iterator

from netmiko import ConnectHandler

from .inventory import Device


@contextmanager
def connect_device(device: Device, password: str | None = None) -> Iterator:
    secret = password or os.environ.get("NET_BACKUP_PASSWORD")
    if not secret:
        raise RuntimeError(
            f"No password for {device.name}. Set NET_BACKUP_PASSWORD or pass --password."
        )

    params = {
        "device_type": device.device_type,
        "host": device.host,
        "username": device.username,
        "password": secret,
        "port": device.port,
        "fast_cli": False,
    }
    connection = ConnectHandler(**params)
    try:
        yield connection
    finally:
        connection.disconnect()