# src/filon/core/config.py
# by LECHAT Jérôme; creation date: 12/2026, latest edit: 12/2026

# INTERNAL(S)
import json
import logging
from pathlib import Path

logger = logging.getLogger(__name__)


DEFAULT_DATA: dict[str, str | int | float | bool] = {
    "browser_path": "",
    "headless": True,
    "max_fetch_tier": "dynamic",
    "max_sitemap_depth": 5,
    "proxy": "",
    "request_delay": 0.3,
    "timeout": 15,
    "user_agent": ""
}
DEFAULT_PATH: Path = Path.home() / ".filon" / "config.json"

# === Public Method(s) ===
def load_config(path: Path = DEFAULT_PATH) -> dict[str, str | int | float | bool]:
    """ TODO """

    if not path.exists():
        config = DEFAULT_DATA.copy()
        save_config(new=config)
        return config

    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError) as exc:
        logger.warning("Invalid or unreadable config at %s (%s); using defaults.", path, exc)
        return DEFAULT_DATA.copy()

    if not isinstance(raw, dict):
        return DEFAULT_DATA.copy()

    # Fusionne avec DEFAULT_CONFIG pour que toute nouvelle clé ajoutée plus tard soit présente
    return {**DEFAULT_DATA, **{str(k): str(v) for k, v in raw.items()}}


def save_config(new: dict[str, str | int | float | bool], path: Path = DEFAULT_PATH) -> None:
    """ Save configuration dictionary to disk as formatted JSON. """
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(new, indent=2, ensure_ascii=False), encoding="utf-8")
