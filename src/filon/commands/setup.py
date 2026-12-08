# src/filon/commands/setup.py
# by LECHAT Jérôme; creation date: 12/2026, latest edit: 12/2026

# INTERNAL(S)
import argparse
import logging

logger = logging.getLogger(__name__)


def run_setup(arg: str) -> None:
    parser: argparse.ArgumentParser = _setup_parser()

    try:
        tokens: list[str] = arg.split()
        args: argparse.Namespace = parser.parse_args(tokens)
    except SystemExit:
        return

    URL: str = args.url
    MODE: str = args.output_format

    return

def _setup_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="setup", add_help=False)
    parser.add_argument("url", type=str, help="URL config to setup")
    parser.add_argument(
        "output_format",
        type=str,
        nargs="?",
        choices=["json", "db"],
        default="json",
        help="Save format (default: JSON)",
    )
    return parser
