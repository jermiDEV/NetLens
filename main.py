
import os
import runpy
import sys


def main():
    cli = os.path.join(os.path.dirname(os.path.abspath(__file__)), "__main__.py")
    sys.argv[0] = cli
    runpy.run_path(cli, run_name="__main__")


if __name__ == "__main__":
    main()
