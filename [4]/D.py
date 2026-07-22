import re
import sys


def replace(match: re.Match[str]) -> str:
    bef_open, aft_open = match.group(1), match.group(2)
    lat1, step1, lat2 = match.group(3), match.group(4), match.group(5)
    step2 = match.group(6)
    lon1, step3, lon2 = match.group(7), match.group(8), match.group(9)
    bef_close, aft_close = match.group(10), match.group(11)
    return f"GeoDistance{bef_open}({aft_open}{lat1}{step1}{lon1}{step2}{lat2}{step3}{lon2}{bef_close}){aft_close}"


def main() -> None:
    template = re.compile(
        r"CalcDistance"
        r"(\s*)"
        r"\((\s*)"
        r"([^(),\s]+)"
        r"(\s*,\s*)"
        r"([^(),\s]+)"
        r"(\s*,\s*)"
        r"([^(),\s]+)"
        r"(\s*,\s*)"
        r"([^(),\s]+)"
        r"(\s*)"
        r"\)"
        r"(\s*)"
    )
    program = sys.stdin.read()
    program = template.sub(replace, program)
    sys.stdout.write(program)


if __name__ == "__main__":
    main()
