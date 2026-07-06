# Network Config Backup

Small Python utility to back up **running configuration** from Cisco IOS-style devices over SSH using [Netmiko](https://github.com/ktbyers/netmiko).

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

Copy `devices/devices.csv` and add your devices. Password is read from the environment (recommended):

```bash
export NET_BACKUP_PASSWORD='your-device-password'
```

## Usage

```bash
python -m src.main
python -m src.main --device lab-router -v
python -m src.main --inventory devices/devices.csv --output-dir devices/backups
```

Backups are written as `devices/backups/<device-name>_<timestamp>.cfg`.

## Inventory CSV

| Column       | Required | Description                          |
|-------------|----------|--------------------------------------|
| `name`      | yes      | Friendly label                       |
| `host`      | yes      | Management IP or hostname            |
| `username`  | yes      | SSH username                         |
| `device_type` | no     | Netmiko device type (default `cisco_ios`) |
| `port`      | no       | SSH port (default `22`)              |

## Notes

- Requires SSH reachability and valid credentials.
- Uses `show running-config`; adjust `device_type` for other platforms supported by Netmiko.
- Example host `192.0.2.10` is documentation-only (TEST-NET).