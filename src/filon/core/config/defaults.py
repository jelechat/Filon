# src/filon/core/config/defaults.py
# by LECHAT Jérôme; creation date: 12/2026, latest edit: 12/2026

# INTERNAL(S)
from pathlib import Path

# VARIABLE(S)
DEFAULT_CONFIG: dict[str, str | int | float | bool] = {
    "browser_path": "",
    "headless": True,
    "max_fetch_tier": "dynamic",
    "max_sitemap_depth": 5,
    "proxy": "",
    "request_delay": 0.3,
    "timeout": 15,
    "user_agent": ""
} # TODO: add other setting(s) if needed
DEFAULT_CONFIG_PATH: Path = Path.home() / ".filon" / "config.json"

# ===  ===
DEFAULT_WEBSITES: dict[str, str | int | float | bool | dict] = {
    "schema_version": 1,
    "sites": {}
} # TODO: add other setting(s) if needed
DEFAULT_WEBSITES_PATH: Path = Path.home() / ".filon" / "websites.json"

DEFAULT_SITE_TEMPLATE = {
    "domain": "",
    "platform": None,
    "discovery": {
        "sitemap": "",
        "search": {"method": "GET", "url": "", "params": {}, "headers": {}},
        "slug_index": True, # does URL content article name ? (NOTE: set to True by default)
    },
    "extraction": {
        "jsonld": {},
        "selectors": {},
    },
    "identity": {"ean": "", "mpn": ""},
    "rate_limit": {"delay_ms": 1000}
}

DEFAULT_HEADERS: dict[str, str] = {
    "accept_language": "fr-FR,fr;q=0.9,en-US;q=0.8,en;q=0.7",
    "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8",
}

DEFAULT_JSONLD_SCHEMA: dict[str, list[str]] = {
    "name": ["name"],
    "brand": ["brand.name", "brand"],
    "sku": ["sku", "offers.sku", "offers.0.sku"],
    "mpn": ["mpn", "offers.mpn", "offers.0.mpn"],
    "ean": ["gtin13", "gtin", "gtin14", "gtin12", "ean", "offers.gtin13", "offers.0.gtin13"],
    "price": ["offers.price", "offers.0.price", "offers.lowPrice", "offers.priceSpecification.price"],
    "currency": ["offers.priceCurrency", "offers.0.priceCurrency"],
    "availability": ["offers.availability", "offers.0.availability"]
  }
