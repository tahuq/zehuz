# zehuz

Lint-style global keys checks for INI and config files, implemented in Python with zero dependencies.

Global keys checks for INI and config files (python, single file, no dependencies)

## Documentation

- [Usage](./USAGE.md)
- [Design](./DESIGN.md)

## Quick start

```sh
python -m zehuz sample.ini
```

From code:

```python
from main import run

code = run(["--json", "sample.ini"])
raise SystemExit(code)
```

Returns 0 if nothing was found, 1 if any check failed, 2 if the input could not be read.

## The problem

Edge cases drive this project. Example one: section names may or may not be case-sensitive. Example two: there is no INI standard; every parser picks its own comment and escape rules.

## Setup

```sh
pip install git+https://github.com/tahuq/zehuz
```

Zero dependencies; requires Python 3.10 or newer.

## Checks

- Line continuation with leading whitespace is a Python configparser feature.
- Repeated keys either override, append or raise, depending on the library.
- Inline comments after a value are part of the value for some parsers.
- Keys outside any section are accepted by some parsers and rejected by others.

## Command-line options

| Option | Effect |
|---|---|
| `--json` | emit a JSON array of findings |
| `--no-output` | only the exit status matters |
| `--apply` | write fixes to a new file |
| `--stop` | halt after the first failing check |
| `--from-stdin` | take input on standard input |

## Not supported

Pathological inputs may be slow; correctness wins.

## Common questions

**Large inputs?**
It reads settings incrementally, so memory use stays low.

**Same input, same output?**
Yes, byte for byte.

**Why not a full framework?**
This is meant to be dropped into a script without adding a dependency tree.

**CI friendly?**
Yes; exit status plus optional JSON.


## Reporting issues

Please paste the exact input; most bugs are edge cases.

## Reference

Section names may or may not be case-sensitive. There is no INI standard; every parser picks its own comment and escape rules. Line continuation with leading whitespace is a Python configparser feature. Repeated keys either override, append or raise, depending on the library. Inline comments after a value are part of the value for some parsers. Keys outside any section are accepted by some parsers and rejected by others.

## Example run

```
[WARN] zehuz setting=1 section names may or may not be case-sensitive
[OK] zehuz setting=2 there is no INI standard; every parser picks its own comment
[FIXABLE] zehuz setting=3 line continuation with leading whitespace is a Python config
[WARN] zehuz setting=4 repeated keys either override, append or raise, depending on
[WARN] zehuz setting=5 inline comments after a value are part of the value for some
[WARN] zehuz setting=6 keys outside any section are accepted by some parsers and re
```

## How it is tested

Tests run every check against small inputs and compare the result with a golden file. Regressions get a new golden file.

## Principles

Everything is a command-line option. Stable ordering of results. Results on stdout, errors on stderr.

## Releases

- 0.1.0 published as a GitHub release.
