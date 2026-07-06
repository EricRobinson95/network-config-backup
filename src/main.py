#!/usr/bin/env python3
"""CLI entry point for network configuration backups."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from src.backup import backup_running_config
from src.inventory import load_inventory
from src.logger import setup_logging


def parse_args(argv: list[str] | None = None) -> argparse.Namespace:
    root = Path(__file__).resolve().parent.parent
    parser = argparse.ArgumentParser(
        description="Backup running configuration from network devices via SSH."
    )
    parser.add_argument(
        "--inventory",
        type=Path,
        default=root / "devices" / "devices.csv",
        help="Path to device inventory CSV (default: devices/devices.csv)",
    )
    parser.add_argument(
        "--output-dir",
        type=Path,
        default=root / "devices" / "backups",
        help="Directory for saved configuration files",
    )
    parser.add_argument(
        "--device",
        action="append",
        dest="devices",
        metavar="NAME",
        help="Backup only devices matching NAME (repeatable). Default: all devices.",
    )
    parser.add_argument("--password", help="Device enable/SSH password (overrides NET_BACKUP_PASSWORD)")
    parser.add_argument("-v", "--verbose", action="store_true")
    return parser.parse_args(argv)


def main(argv: list[str] | None = None) -> int:
    args = parse_args(argv)
    log = setup_logging(args.verbose)

    try:
        inventory = load_inventory(args.inventory)
    except (OSError, ValueError) as exc:
        log.error("%s", exc)
        return 1

    if args.devices:
        wanted = {n.lower() for n in args.devices}
        inventory = [d for d in inventory if d.name.lower() in wanted]
        if not inventory:
            log.error("No inventory entries matched --device filter")
            return 1

    failures = 0
    for device in inventory:
        try:
            path = backup_running_config(device, args.output_dir, password=args.password)
            log.info("Backed up %s -> %s", device.name, path)
        except Exception as exc:  # noqa: BLE001 — CLI reports per-device errors
            log.error("Failed to back up %s: %s", device.name, exc)
            failures += 1

    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())