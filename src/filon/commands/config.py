# src/filon/commands/config.py
# by LECHAT Jérôme; creation date: 12/2026, latest edit: 12/2026

# INTERNAL(S)
import argparse

# MODULE(S)
from filon.core.config.settings import (
    DEFAULT_CONFIG,
    DEFAULT_CONFIG_PATH,
    load_config,
    save_config,
)


# === Public Method(s) ===
def run_config(arg: str) -> None:
    parser: argparse.ArgumentParser = _config_parser()

    try:
        tokens: list[str] = arg.split()
        args: argparse.Namespace = parser.parse_args(tokens)
    except SystemExit:
        return

    CONFIG: dict[str, str | int | float | bool] = load_config(data=DEFAULT_CONFIG, path=DEFAULT_CONFIG_PATH)
    SUBCOMMAND: str = args.subcommand

    if SUBCOMMAND == "set":
        CONFIG[args.key] = args.value
        save_config(new=CONFIG, path=DEFAULT_CONFIG_PATH)

    elif SUBCOMMAND == "get":
        if args.key:
            print(CONFIG.get(args.key, "Unknown parameter"))
        else:
            for key, value in CONFIG.items():
                print(f"{key}: {value}")
    return

# === Private Method(s) ===
def _config_parser() -> argparse.ArgumentParser:
    """ Local ArgumentParser. """
    parser = argparse.ArgumentParser(prog="config", add_help=False)
    subparser = parser.add_subparsers(dest="subcommand", required=True)

    subparser_set = subparser.add_parser("set", add_help=False)
    subparser_set.add_argument(
        "key",
        type=str,
        help=""
    )
    subparser_set.add_argument(
        "value",
        type=str or int,
        help=""
    )

    subparser_get = subparser.add_parser("get", add_help=False)
    subparser_get.add_argument(
        "key",
        type=str,
        nargs="?",
        help="",
    )

    return parser
