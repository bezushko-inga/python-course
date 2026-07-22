import json
import copy


def main() -> None:
    config = json.loads(input())
    while True:
        try:
            line = input().strip()
        except EOFError:
            break
        if not line:
            continue
        path, val = line.split()
        val = int(val)
        cfg = copy.deepcopy(config)

        dirs = path.split("/")
        curdir = cfg
        for d in dirs[:-1]:
            if d not in curdir or not isinstance(curdir[d], dict):
                curdir[d] = {}
            curdir = curdir[d]

        curdir[dirs[-1]] = val
        print(json.dumps(cfg))


if __name__ == "__main__":
    main()
