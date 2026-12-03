#!/usr/bin/env python3
# -*- coding: utf-8 -*-
# Author: @spacemany2k38
# 2026-12-03

import sys
from pathlib import Path

if __name__ == "__main__" and __package__ is None:
    sys.path.append(str(Path(__file__).resolve().parent.parent))
    __package__ = "app"

from app import __version__
from app.core.subnet import contains, describe
from app.utils.doc_reader import format_help, read_app_doc

NAME = "cidr"
EXIT_ERROR = 2


def print_help() -> None:
    print(format_help(NAME))


def print_version() -> None:
    print(read_app_doc(NAME).get("version", __version__))


def _die(message: str) -> None:
    print(f"{NAME}: {message}", file=sys.stderr)
    sys.exit(EXIT_ERROR)


def main() -> int:
    args = sys.argv[1:]

    if not args or args[0] in ("-h", "--help", "help"):
        print_help()
        return 0

    if args[0] in ("-v", "--version"):
        print_version()
        return 0

    if len(args) > 2:
        _die("expected a CIDR block, optionally followed by one address")

    try:
        if len(args) == 2:
            block, address = args
            if contains(block, address):
                print(f"{address} is inside {block}")
                return 0
            print(f"{address} is outside {block}")
            return 1
        rows = describe(args[0])
    except ValueError as error:
        _die(str(error))

    width = max(len(label) for label, _ in rows)
    for label, value in rows:
        print(f"{label:<{width}}  {value}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
