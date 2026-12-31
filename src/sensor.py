from pathlib import Path


def find_battery_dir() -> Path | None:
    base = Path("/sys/class/power_supply")
    bats = sorted(base.glob("BAT*"))
    return bats[0] if bats else None


def read_battery() -> dict:
    bat_dir = find_battery_dir()
    if bat_dir is None:
        return {"status": "Unknown", "capacity": None}

    status = (bat_dir / "status").read_text().strip()
    capacity = int((bat_dir / "capacity").read_text().strip())
    return {"status": status, "capacity": capacity}
