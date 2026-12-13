# src/filon/core/config/settings.py
# by LECHAT Jérôme; creation date: 12/2026, latest edit: 12/2026

# INTERNAL(S)
import json
import logging
from pathlib import Path

# MODULE(S)
from filon.core.config.defaults import (
    DEFAULT_CONFIG,
    DEFAULT_CONFIG_PATH,
    DEFAULT_WEBSITES,
    DEFAULT_WEBSITES_PATH,
)

logger = logging.getLogger(__name__)

# === Public Method(s) ===
def load_config(data: dict = DEFAULT_CONFIG, path: Path = DEFAULT_CONFIG_PATH) -> dict[str, str | int | float | bool]:
    """ TODO """

    if not path.exists():
        config = data.copy()
        save_config(new=config)
        return config

    try:
        raw = json.loads(path.read_text(encoding="utf-8"))
    except (json.JSONDecodeError, OSError) as exc:
        logger.warning("Invalid or unreadable config at %s (%s); using defaults.", path, exc)
        return data.copy()

    if not isinstance(raw, dict):
        return data.copy()

    # unwrap current and new content
    return {**data, **raw}


def save_config(new: dict[str, str | int | float | bool], path: Path = DEFAULT_CONFIG_PATH) -> None:
    """ Save configuration dictionary to disk as formatted JSON. """
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(new, indent=2, ensure_ascii=False), encoding="utf-8")
