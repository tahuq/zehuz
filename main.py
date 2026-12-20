"""Global keys checks for INI and config files (python, single file, no dependencies)"""
import sys

def is_section(line):
    return line.startswith("[") and line.endswith("]")


def check(items):
    """Report key = value lines that appear before the first [section] header."""
    findings = []
    in_section = False
    for idx, item in enumerate(items, 1):
        if is_section(item):
            in_section = True
        elif not in_section and ("=" in item or ":" in item):
            key = item.split("=")[0].split(":")[0].strip()
            findings.append((idx, item, "global-key", f"key {key} is outside any section"))
    return findings


def read_items(text: str) -> list[str]:
    items = []
    for line in text.splitlines():
        line = line.strip()
        if line and not line.startswith(('#', ';')):
            items.append(line)
    return items


def run(args: list[str]) -> int:
    path = None
    from_stdin = False
    i = 0
    while i < len(args):
        arg = args[i]
        if arg in ("--from-stdin", "-"):
            from_stdin = True
        elif arg.startswith("-"):
            print(f"zehuz: unknown option {arg}", file=sys.stderr)
            return 2
        else:
            path = arg
        i += 1
    try:
        if from_stdin:
            text = sys.stdin.read()
        elif path is not None:
            with open(path, encoding="utf-8") as handle:
                text = handle.read()
        else:
            print("zehuz: give a file or --from-stdin", file=sys.stderr)
            return 2
    except (OSError, UnicodeDecodeError) as exc:
        print(f"zehuz: cannot read input: {exc}", file=sys.stderr)
        return 2
    items = read_items(text)
    findings = check(items)
    findings.sort(key=lambda f: (f[0], f[2]))
    if findings:
        for idx, value, kind, message in findings:
            print(f"zehuz: line {idx}: [{kind}] {message} ({value})")
    else:
        print(f"zehuz: {len(items)} lines ok")
    return 1 if findings else 0


if __name__ == "__main__":
    raise SystemExit(run(sys.argv[1:]))
