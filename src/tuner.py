from pathlib import Path
import subprocess


def set_governor(governor: str) -> list[str]:
    applied = []
    for path in sorted(Path("/sys/devices/system/cpu").glob("cpu[0-9]*/cpufreq/scaling_governor")):
        try:
            path.write_text(f"{governor}\n")
            applied.append(str(path))
        except PermissionError:
            pass
    return applied


def set_power_profile(profile: str) -> bool:
    try:
        res = subprocess.run(
            ["powerprofilesctl", "set", profile],
            capture_output=True,
            text=True,
            check=False,
        )
        return res.returncode == 0
    except FileNotFoundError:
        return False


def apply_mode(status: str, profiles: dict) -> dict:
    is_charging = status in ("Charging", "Full")
    cfg = profiles["charging"] if is_charging else profiles["discharging"]
    profile_ok = set_power_profile(cfg["profile"])
    gov_paths = set_governor(cfg["governor"])
    return {
        "mode": "charging" if is_charging else "discharging",
        "profile": cfg["profile"],
        "profile_ok": profile_ok,
        "governor": cfg["governor"],
        "governor_count": len(gov_paths),
    }
