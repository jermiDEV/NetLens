"""Console entry point for the NetLens Windows build.

The CLI/GUI implementation lives in ``__main__.py`` so the project can be
started directly with ``python __main__.py`` as well as through an installed
``netlens`` command. This shim just hands control to that implementation.
"""

import os
import runpy
import sys


def main():
    cli = os.path.join(os.path.dirname(os.path.abspath(__file__)), "__main__.py")
    sys.argv[0] = cli
    runpy.run_path(cli, run_name="__main__")


if __name__ == "__main__":
    main()
