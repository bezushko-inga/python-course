import sys

tests = [
    ["prog", "--verbose", "generate", "-m", "mig", "-n", "5", "-d", "7"],
    ["prog", "generate", "-v", "-m", "aig", "-n", "3", "-c", "10"],
    ["prog", "check"],
    ["prog", "check", "--algorithm", "full", "aig1.txt", "aig2.txt"],
]

for args in tests:
    sys.argv = args
    print(args)
    print(parse_args())
    print(vars(parse_args()))
    print(list(vars(parse_args()).items()))
    print("-" * 40)
