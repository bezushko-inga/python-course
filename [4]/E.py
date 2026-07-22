import argparse
import sys


def setup() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser()
    subparsers = parser.add_subparsers(dest="mode", required=True)
    parser.add_argument("-v", "--verbose", action="store_true")

    generate = subparsers.add_parser("generate")
    check = subparsers.add_parser("check")

    generate.add_argument(
        "-m", "--model", required=True, choices=["aig", "mig", "xaig", "xmig"]
    )
    generate.add_argument("-n", "--variables", required=True, type=int)
    group = generate.add_mutually_exclusive_group(required=True)
    group.add_argument("-c", "--complexity", type=int)
    group.add_argument("-d", "--depth", type=int)

    check.add_argument(
        "-a", "--algorithm", default="simple", choices=["simple", "full"]
    )
    check.add_argument("circuits", nargs="+")

    return parser


def parse_args() -> argparse.Namespace:
    parser = setup()
    return parser.parse_args()


def main() -> None:
    exec(sys.stdin.read())


if __name__ == "__main__":
    main()
