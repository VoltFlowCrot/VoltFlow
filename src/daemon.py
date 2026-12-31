from pathlib import Path
import time
from src.sensor import read_battery
from src.tuner import apply_mode


def load_config(path: Path) -> dict:
    config = {
        "interval_sec": 5,
        "charging": {"governor": "performance", "profile": "performance"},
        "discharging": {"governor": "powersave", "profile": "power-saver"},
    }
    section = None
    for raw in path.read_text().splitlines():
        line = raw.strip()
        if not line or line.startswith("#"):
            continue
        if line.startswith("[") and line.endswith("]"):
            section = line[1:-1].strip().lower()
            continue
        if "=" in line:
            k, v = [x.strip() for x in line.split("=", 1)]
            if section is None and k == "interval_sec":
                config["interval_sec"] = int(v)
            elif section in ("charging", "discharging"):
                config[section][k] = v
    return config


def main() -> None:
    root = Path(__file__).resolve().parent.parent
    cfg = load_config(root / "config" / "profiles.conf")
    last_status = None

    while True:
        bat = read_battery()
        status = bat["status"]
        if status != last_status and status != "Unknown":
            result = apply_mode(status, cfg)
            print(f"[{bat['capacity']}%] {status} -> {result}", flush=True)
            last_status = status
        time.sleep(cfg["interval_sec"])


if __name__ == "__main__":
    main()
