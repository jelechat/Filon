# src/filon/commands/sites.py
# by LECHAT Jérôme; creation date: 12/2026, latest edit: 12/2026

# INTERNAL(S)
import argparse

# MODULE(S)
from filon.core.config.settings import (
    DEFAULT_WEBSITES,
    DEFAULT_WEBSITES_PATH,
    load_config,
    save_config,
)


# === Public Method(s) ===
def run_sites(arg: str) -> None:
    parser: argparse.ArgumentParser = _sites_parser()

    try:
        tokens: list[str] = arg.split()
        args: argparse.Namespace = parser.parse_args(tokens)
    except SystemExit:
        return

    CONFIG: dict[str, str | int | float | bool] = load_config(data=DEFAULT_WEBSITES, path=DEFAULT_WEBSITES_PATH)
    SUBCOMMAND: str = args.subcommand

    if SUBCOMMAND == "add":
        pass # TODO

    elif SUBCOMMAND == "remove":
        pass # TODO

    elif SUBCOMMAND == "show":
        pass # TODO

    elif SUBCOMMAND == "list":
        pass # TODO

    return

# === Private Method(s) ===
def _sites_parser() -> argparse.ArgumentParser:
    """ Local ArgumentParser. """
    parser = argparse.ArgumentParser(prog="sites", add_help=False)
    subparser = parser.add_subparsers(dest="subcommand", required=True)

    subparser_set = subparser.add_parser("add", add_help=False)
    subparser_set.add_argument(
        "url",
        type=str,
        help=""
    )

    subparser_set = subparser.add_parser("remove", add_help=False)
    subparser_set.add_argument(
        "url",
        type=str,
        help=""
    )

    subparser_set = subparser.add_parser("show", add_help=False)
    subparser_set.add_argument(
        "url",
        type=str,
        help=""
    )

    subparser_get = subparser.add_parser("list", add_help=False)

    return parser
