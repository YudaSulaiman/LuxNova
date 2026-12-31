import argparse

from . import daily


def main() -> None:
    parser = argparse.ArgumentParser(prog="luxnova", description="Dot Abyss tools")
    commands = parser.add_subparsers(dest="command", required=True)
    commands.add_parser("daily", help="Advance through login to the home map")
    parser.parse_args()
    try:
        daily.run()
    except (ValueError, RuntimeError, TimeoutError) as error:
        parser.exit(1, f"{error}\n")


if __name__ == "__main__":
    main()
