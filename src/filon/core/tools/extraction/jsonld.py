# src/filon/core/tools/extraction/jsonld.py
# by LECHAT Jérôme; creation date: 12/2026, latest edit: 12/2026

# INTERNAL(S)
import json
from urllib.parse import urljoin

# EXTERNAL(S)
from scrapling.parser import Selector

# MODULE(S)
from filon.core.config.defaults import DEFAULT_JSONLD_SCHEMA
from filon.core.utils.parser import clean_ean, parse_price


# === Public Method(s) ===
def extract_product_jsonld(page: Selector, schema: dict[str, list[str]] = DEFAULT_JSONLD_SCHEMA) -> dict[str, str | int | float] | None:
    scripts = page.xpath("//script[@type='application/ld+json']")

    for script in scripts:
        text = script.xpath("string(.)").get()
        if not text:
            continue
        try:
            content = json.loads(text)
        except json.JSONDecodeError:
            continue

        # normalizing
        candidates = []
        if isinstance(content, list):
            candidates.extend(content)
        elif isinstance(content, dict):
            if "@graph" in content and isinstance(content["@graph"], list):
                candidates.extend(content["@graph"])
            else:
                candidates.append(content)

        # we only want the type == "Product"
        for item in candidates:
            if not isinstance(item, dict):
                continue
            item_type = item.get("@type")
            if item_type == "Product" or (isinstance(item_type, list) and "Product" in item_type):
                DATA: dict = {}
                for type, candidate in schema.items():
                    for path in candidate:
                        value = _extract_data(item, path)
                        if value is not None:
                            DATA[type] = value
                            break
                return DATA

    return None

# === Private Method(s) ===
def _extract_data(data: dict, path: str) -> str | int | float | None:
    current = data
    for part in path.split("."):
        if isinstance(current, dict):
            current = current.get(part)
        elif isinstance(current, list) and part.isdigit():
            idx = int(part)
            current = current[idx] if idx < len(current) else None
        else:
            return None

        if current is None:
            return None

    return current if isinstance(current, str | int | float) and not isinstance(current, bool) else None

def _normalize_product(raw: dict) -> dict:
    return {
        "name": raw["name"].strip() if isinstance(raw.get("name"), str) else None,
        "brand": raw["brand"].strip().title() if isinstance(raw.get("brand"), str) else None,
        "sku": str(raw["sku"]).strip() if raw.get("sku") is not None else None,
        "mpn": str(raw["mpn"]).strip().upper() if raw.get("mpn") is not None else None,
        "gtin13": clean_ean(raw.get("gtin13")),  # into str | None
        "price": parse_price(raw.get("price")),  # into float | None
    }
