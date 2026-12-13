# src/filon/core/utils/parser.py
# by LECHAT Jérôme; creation date: 12/2026, latest edit: 12/2026

# INTERNAL(S)
import re


def parse_price(value: str | int | float | None) -> float:
    if value is None or isinstance(value, bool):
        return 0.0

    # if already correct, abort
    if isinstance(value, int | float):
        return float(value)

    text = value.strip()
    if text in ("", "-", "None"):
        return 0.0

    try:
        clean = (
            text.lower()
            .replace("€", "")
            .replace("htva", "")
            .replace("ttc", "")
            .replace("\xa0", "")
            .replace("\u200e", "")
            .strip()
        )
        clean = re.sub(r"[^\d,\.]", "", clean)
        if not clean:
            return 0.0

        if "," in clean and "." in clean:
            if clean.rfind(".") < clean.rfind(","):
                clean = clean.replace(".", "").replace(",", ".")
            else:
                clean = clean.replace(",", "")
        elif "," in clean:
            clean = clean.replace(",", ".")

        return float(clean)
    except ValueError:
        return 0.0


def clean_ean(raw: str | int | None) -> str | None:
    if raw is None:
        return None
    cleaned = "".join(filter(str.isalnum, str(raw))).upper()
    return cleaned if cleaned and cleaned != "NONE" else None
