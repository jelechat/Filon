# src/filon/cli.py
# by LECHAT Jérôme; creation date: 12/2026, latest edit: 12/2026

# INTERNAL(S)
import cmd
import logging

# MODULE(S)
from filon.commands.config import run_config
from filon.commands.scan import run_scan
from filon.commands.setup import run_setup
from filon.commands.sites import run_sites

# GLOBAL VARIABLE(S)
BANNER = r"""
     /$$$$$$$$ /$$$$$$ /$$        /$$$$$$  /$$   /$$
    | $$_____/|_  $$_/| $$       /$$__  $$| $$$ | $$
    | $$        | $$  | $$      | $$  \ $$| $$$$| $$
    | $$$$$     | $$  | $$      | $$  | $$| $$ $$ $$
    | $$__/     | $$  | $$      | $$  | $$| $$  $$$$
    | $$        | $$  | $$      | $$  | $$| $$\  $$$
    | $$       /$$$$$$| $$$$$$$$|  $$$$$$/| $$ \  $$
    |__/      |______/|________/ \______/ |__/  \__/ VER. 0.0.1
"""
CREDITS = "By LECHAT Jérôme\n\n"
HELPER = "Type 'help' to see the available commands, or 'exit' to quit.\n"



class FilonShell(cmd.Cmd):
    intro = (
        f"{BANNER}\n"
        f"{CREDITS}"
        f"{HELPER}"
    )
    prompt = "Filon > "

    # === exit command(s) ===
    def do_exit(self, arg: str) -> bool:
        """ Leaving the Filon shell. """
        print("Closing Filon...")
        return True  # returning True closes cmdloop()

    def do_quit(self, arg: str) -> bool:
        """ Alias to leave the Filon shell. """
        return self.do_exit(arg)

    # === main command(s)/function(s) ===
    def do_config(self, arg: str) -> None:
        """ Manage the Filon config file (path of installation, ...TBD): config <set/get/...> <browser_path/...> """
        run_config(arg=arg)

    def do_scan(self, arg: str) -> None:
        """ Scan the given URL for sitemaps and save the content into a DB or JSON (default): scan <url> (<db/json>) """
        run_scan(arg=arg)

    def do_setup(self, arg: str) -> None:
        """ Create or edit the setup JSON file containing target value(s) the user needs: setup <url> """
        run_setup(arg=arg)

    def do_sites(self, arg: str) -> None:
        """ TODO """
        run_sites(arg=arg)

    # === default command(s)/function(s) ===
    def emptyline(self) -> None:
        """ Don't do anything if no input or just enter-spamming (annoying user). """
        pass

    def default(self, line: str) -> None:
        """ Handle unknown command(s) given. """
        print(f"Unknown command: '{line}'. {HELPER}")

def main() -> None:
    logging.basicConfig(
        level=logging.INFO,
        format="[%(levelname)s] %(message)s",
    )
    try:
        FilonShell().cmdloop()
    except KeyboardInterrupt:
        print("\nClosing Filon...")

if __name__ == '__main__':
    main()
