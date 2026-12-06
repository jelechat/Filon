# src/filon/commands/setup.py
# by LECHAT Jérôme; creation date: 12/2026, latest edit: 12/2026

# INTERNAL(S)
import argparse


def run_setup(arg: str) -> None:
    parser = _setup_parser()

    try:
        tokens = arg.split()
        args = parser.parse_args(tokens)
    except SystemExit:
        return

    if arg is None:
        print(f"{HELPER}")
        return

    URL: str = args.url
    return

def _setup_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(prog="setup", add_help=False)
    parser.add_argument("url", type=str, help="URL config to setup")
    return parser
