# src/filon/commands/scan.py
# by LECHAT Jérôme; creation date: 12/2026, latest edit: 12/2026

# INTERNAL(S)
import argparse
import logging
from urllib.parse import SplitResult, urlsplit, urlunsplit

# MODULE(S)
from filon.core.sitemap import *

logger = logging.getLogger(__name__)


# === Public Method(s) ===
def run_scan(arg: str) -> None:
    parser: argparse.ArgumentParser = _scan_parser()

    try:
        tokens: list[str] = arg.split()
        args: argparse.Namespace = parser.parse_args(tokens)
    except SystemExit:
        return

    URL: str = args.url
    MODE: str = args.output_format

    if not _is_safe_url(url=URL):
        print("Unvalid link given")
        return

    if not _is_sitemap(url=URL): # TODO: manage the case where a site has no sitemap, should still being able to search
        print("No sitemaps found")
        return

    return

# === Private Method(s) ===
def _scan_parser() -> argparse.ArgumentParser:
    """ Local ArgumentParser. """
    parser = argparse.ArgumentParser(prog="scan", add_help=False)
    parser.add_argument("url", type=str, help="URL to scan")
    parser.add_argument(
        "output_format",
        type=str,
        nargs="?",
        choices=["json", "db"],
        default="json",
        help="Save format (default: JSON)",
    )
    return parser

def _is_safe_url(url: str) -> bool:
    """ Validate scheme, host and port against the configured domain (SSRF guard). """

    # TODO: needs more security enforcement

    try:
        parsed: SplitResult = urlsplit(url)
        port: int | None = parsed.port
    except ValueError:
        return False

    if parsed.scheme not in ("http", "https"):
        return False

    if port is not None and port not in (80, 443):
        return False

    if parsed.username or parsed.password:
        return False

    if parsed.hostname is None:
        return False

    return True

def _is_sitemap(url: str) -> list[str]:
    """ Search for sitemaps in the given URL """

    # TODO: needs more security enforcement

    try:
        parsed: SplitResult = urlsplit(url)
    except ValueError:
        return []

    BASE_URL = urlunsplit((parsed.scheme, parsed.netloc, "", "", ""))
    SITEMAPS: list[str] = []

    return SITEMAPS
