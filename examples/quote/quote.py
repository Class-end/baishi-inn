"""Compare two synthetic supplier quotes. All amounts are in fen (0.01 yuan)."""

import argparse
import json


def quote(qty: int, mode: str = "box") -> dict:
    """Quote A with shipping included and B with per-box or per-order shipping."""
    if type(qty) is not int or qty <= 0:
        raise ValueError("qty must be a positive integer")
    if not isinstance(mode, str) or mode not in ("box", "order"):
        raise ValueError("mode must be 'box' or 'order'")

    # Each started box holds up to four items, including a partial last box.
    charges = (qty + 3) // 4 if mode == "box" else 1
    a = 1980 * qty
    b = 1860 * qty + 400 * charges
    if a < b:
        pick = "A"
    elif b < a:
        pick = "B"
    else:
        pick = "tie"
    return {"a": a, "b": b, "pick": pick}


def main():
    parser = argparse.ArgumentParser(description=__doc__, allow_abbrev=False)
    parser.add_argument("qty", help="positive quantity in ASCII decimal digits")
    parser.add_argument("--mode", choices=("box", "order"), default="box")
    args = parser.parse_args()
    if not (args.qty.isascii() and args.qty.isdecimal()):
        parser.error("qty must contain only ASCII decimal digits")
    try:
        result = quote(int(args.qty, 10), args.mode)
    except ValueError as exc:
        parser.error(str(exc))
    print(json.dumps(result, separators=(",", ":")))


if __name__ == "__main__":
    main()
