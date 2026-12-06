# src/filon/commands/scan.py
# by LECHAT Jérôme; creation date: 12/2026, latest edit: 12/2026

# INTERNAL(S)
import argparse


def run_scan(arg: str) -> None:
    parser: argparse.ArgumentParser = _scan_parser()

    try:
        tokens: list[str] = arg.split()
        args: argparse.Namespace = parser.parse_args(tokens)
    except SystemExit:
        return

    URL: str = args.url
    MODE: str = args.output_format
    return

def _scan_parser() -> argparse.ArgumentParser:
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
