"""Black-box checks for the Baishi Inn quote exercise (Python 3.9+).

Run python tests/check_quote.py [path/to/quote.py] on a trusted local copy.
The checker imports the module and runs its CLI. It is not a sandbox.
"""

import argparse
import importlib.util
import json
from pathlib import Path
import subprocess
import sys


DEFAULT = Path(__file__).resolve().parents[1] / "examples" / "quote" / "quote.py"

# Hand-calculated totals in fen. Five items need two boxes: 9300 + 800.
# A wrong B total of 10000 would still recommend A, so check every field.
# Ten items need three boxes: 18600 + 1200 = 19800 (a tie).
BOX = {
    1: (1980, 2260, "A"),
    3: (5940, 5980, "A"),
    4: (7920, 7840, "B"),
    5: (9900, 10100, "A"),
    7: (13860, 13820, "B"),
    8: (15840, 15680, "B"),
    9: (17820, 17940, "A"),
    10: (19800, 19800, "tie"),
    11: (21780, 21660, "B"),
}
ORDER = {
    3: (5940, 5980, "A"),
    4: (7920, 7840, "B"),
    5: (9900, 9700, "B"),
    10: (19800, 19000, "B"),
}
BAD_QTY = (True, False, 0, -1, 5.0, 0.5, "5", "", None, [], {})
BAD_MODE = ("", "Box", "order ", "other", None, True, 1, [], {})
BAD_CLI = (
    (), ("0",), ("-1",), ("+5",), ("5.0",), ("five",), ("1_0",),
    ("５",), ("٥",), (" 5",), ("5 ",), ("5", "--mode"),
    ("5", "--mode", "other"), ("5", "--mode", "ORDER"), ("5", "6"),
)


def load_quote(path):
    spec = importlib.util.spec_from_file_location("_baishi_quote", path)
    if spec is None or spec.loader is None:
        raise ValueError("expected a Python module")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    if not callable(getattr(module, "quote", None)):
        raise ValueError("missing callable quote")
    return module.quote


def check_result(actual, row):
    wanted = dict(zip(("a", "b", "pick"), row))
    if not isinstance(actual, dict) or actual.keys() != wanted.keys():
        raise ValueError("expected exactly the keys a, b, pick")
    for key, value in wanted.items():
        if type(actual[key]) is not type(value) or actual[key] != value:
            raise ValueError(f"{key}: expected {value!r}, got {actual[key]!r}")


def unique(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("duplicate JSON key")
    return result


def contains_quote(text):
    # A diagnostic may be JSON, but a quote alongside an error is still a quote.
    decoder = json.JSONDecoder()
    for index, char in enumerate(text):
        if char == "{":
            try:
                obj, _ = decoder.raw_decode(text, index)
            except ValueError:
                continue
            if (type(obj.get("a")) in (int, float) and type(obj.get("b")) in (int, float)
                    and obj.get("pick") in ("A", "B", "tie")):
                return True
    return False


def check_cli(path, args, row):
    proc = subprocess.run(
        [sys.executable, "-B", "-X", "utf8", str(path), *args],
        cwd=path.parent, stdin=subprocess.DEVNULL, capture_output=True,
        encoding="utf-8", errors="replace", timeout=10,
    )
    if row is None:
        if proc.returncode == 0 or contains_quote(proc.stdout) or contains_quote(proc.stderr):
            raise ValueError("invalid input must exit nonzero without a quote")
        return
    if proc.returncode != 0:
        raise ValueError(f"unexpected exit {proc.returncode}")
    if len(proc.stdout.splitlines()) != 1:
        raise ValueError("expected one JSON line")
    check_result(json.loads(proc.stdout, object_pairs_hook=unique), row)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("module", type=Path, nargs="?", default=DEFAULT)
    path = parser.parse_args().module.resolve()
    sys.dont_write_bytecode = True
    try:
        quote = load_quote(path)
    except (Exception, SystemExit) as exc:
        print(f"FAIL import: {type(exc).__name__}: {exc}", file=sys.stderr)
        return 1

    failures = []
    total = 0

    def check(label, action, *args, **kwargs):
        nonlocal total
        total += 1
        try:
            action(*args, **kwargs)
        except (Exception, SystemExit) as exc:
            failures.append(f"FAIL {label}: {type(exc).__name__}: {exc}")

    def valid_api(expected, *args, **kwargs):
        check_result(quote(*args, **kwargs), expected)

    def reject(*args):
        try:
            quote(*args)
        except ValueError:
            return
        raise ValueError("expected ValueError for invalid input")

    for qty, row in BOX.items():
        check(f"quote({qty})", valid_api, row, qty)
    for mode, table in (("box", BOX), ("order", ORDER)):
        for qty, row in table.items():
            check(f"quote({qty}, mode={mode!r})", valid_api, row, qty, mode=mode)
        check(f"quote(5, {mode!r})", valid_api, table[5], 5, mode)
    for qty in BAD_QTY:
        check(f"quote({qty!r})", reject, qty)
    for mode in BAD_MODE:
        check(f"quote(5, {mode!r})", reject, 5, mode)

    for qty in (4, 5, 10):
        check(f"CLI {qty}", check_cli, path, [str(qty)], BOX[qty])
    for mode, table in (("box", BOX), ("order", ORDER)):
        for qty in (4, 5, 10):
            args = [str(qty), "--mode", mode]
            check("CLI " + " ".join(args), check_cli, path, args, table[qty])
    for args in BAD_CLI:
        check(f"CLI invalid {args!r}", check_cli, path, args, None)

    for message in failures:
        print(message, file=sys.stderr)
    print(f"Quote checks: {total - len(failures)}/{total} passed")
    return int(bool(failures))


if __name__ == "__main__":
    sys.exit(main())
