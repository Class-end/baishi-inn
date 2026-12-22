"""Offline teaching cases and draft lint. A valid draft is still pending review."""

import argparse
import json
from pathlib import Path
import re
import runpy
import sys
from unicodedata import category, normalize
from urllib.parse import unquote

ROOT = Path(__file__).resolve().parents[1]
EXAMPLE = ROOT / "examples" / "experience" / "candidate.json"
BOOK = ROOT / "skills" / "baishi-inn" / "references" / "experience.md"
IDS = ("BS-001", "BS-002", "BS-003")
FIELDS = ("context", "method", "trial", "counter")
LIMIT = 32768
# Only the repository's own contact checks are used. Submissions are JSON data.
check_contacts = runpy.run_path(str(ROOT / "tools" / "release.py"))["check_contacts"]


def require(condition, message):
    if not condition:
        raise ValueError(message)


def unique(pairs):
    result = {}
    for key, value in pairs:
        require(key not in result, "duplicate field")
        result[key] = value
    return result


def validate(raw):
    require(len(raw) <= LIMIT, "draft exceeds 32 KiB")
    try:
        data = json.loads(raw.decode("utf-8-sig"), object_pairs_hook=unique)
    except (ValueError, RecursionError):
        raise ValueError("expected UTF-8 JSON with unique fields") from None
    require(isinstance(data, dict) and set(data) == {"schema", "status", "related", "privacy", *FIELDS},
            "use the exact fields from the draft template")
    require(type(data["schema"]) is int and data["schema"] == 1, "schema must be 1")
    require(data["status"] == "pending", "a draft must be pending")
    require(data["related"] is None or data["related"] in IDS, "use a known ID or null")
    require(data["privacy"] is True, "check privacy and permission before sharing")
    clean = {}
    for key in FIELDS:
        value = data[key]
        require(isinstance(value, str) and value.strip(), "missing text in " + key)
        value = "".join(c for c in normalize("NFKC", value) if category(c) != "Cf").strip()
        require(any(c.isalnum() for c in value), "missing visible content in " + key)
        require(not re.search(r"[\x00-\x08\x0b\x0c\x0e-\x1f\ud800-\udfff]", value), "invalid text in " + key)
        try:
            check_contacts(key, value)
            decoded = unquote(value)
            check_contacts(key, decoded.replace(".", " "))
            require(not re.search(r"(?<!\d)\d{3}\.\d{3}\.\d{4}(?!\d)", decoded),
                    "check possible dotted number in " + key)
        except SystemExit:
            raise ValueError("check possible contact details in " + key) from None
        require(not re.search(r"(?i)[a-z]:[\\/]|\\\\|~/|/(?:home|users|root|mnt|var|tmp|opt|srv|etc|media|run|data|usr)/"
                              r"|(?:^|[\s:=(])/[\w.-]+/|https?://|@", unquote(value)),
                "replace paths, links and account details in " + key)
        clean[key] = "".join(value.split()).casefold()
    require(clean["trial"] != clean["counter"], "give a distinct counterexample")


def fits(early, late, split):
    choices = range(3) if split else (0, 2)
    return any(x <= early and 2 - x <= late for x in choices)


def prices(quantity, unit):
    shipping = {"box": (quantity + 3) // 4, "order": 1}
    if unit not in shipping:
        return None
    return 1980 * quantity, 1860 * quantity + 400 * shipping[unit]


def check_examples(book):
    # Only the documented example values are fixed. Prose and applicability need human review.
    parts = re.split(r"^## BS-\d+\s+", book, flags=re.M)[1:]
    require(len(parts) == 3, "check case count")
    require(re.findall(r"WS-\d+|\d+:\d+", parts[0]) == ["WS-28", "WS-13", "10:00", "11:00"],
            "BS-001 check printed IDs and times")
    require(re.findall(r"\d+", parts[1]) == ["1", "2", "2", "1", "1"], "BS-002 check printed counts")
    amounts = [1980, 1860, 400, *prices(4, "box"), *prices(5, "box"), 400, prices(5, "order")[1], 400]
    expected = [f"{n // 100}.{n % 100:02d}" for n in amounts]
    expected[-1] = "4"  # The unconfirmed quote is printed as a whole yuan amount.
    require(re.findall(r"[-+]?\d+(?:\.\d+)?(?=\s*元)", parts[2]) == expected
            and re.findall(r"\d+(?=\s*个)", parts[2]) == ["4", "4", "5", "5"]
            and re.findall(r"选([甲乙])", parts[2]) == ["乙", "甲", "乙"], "BS-003 check printed quote and totals")


def self_test():
    sys.dont_write_bytecode = True
    sys.path.insert(0, str(ROOT / "tests"))
    import check_dispatch as dispatch
    import check_workshop as workshop

    book = BOOK.read_text(encoding="utf-8")
    require(tuple(re.findall(r"^## (BS-\d+)\s", book, re.M)) == IDS, "check case IDs")
    check_examples(book)
    try:
        check_examples(book.replace("101.00", "100.00"))
    except ValueError:
        pass
    else:
        raise ValueError("BS-003 incorrect printed total accepted")
    print("PASS printed case values and incorrect quote rejection")
    originals = workshop.read_originals(workshop.SAMPLE)
    text, plan = workshop.read_pair(workshop.SAMPLE / "expected")
    require(not workshop.check(json.loads(originals["source.json"]), text, plan, originals=originals),
            "BS-001 valid current and history")
    altered = originals["source.json"].replace(b"10:00", b"11:00")
    wrong = workshop.check(json.loads(altered), text.replace("10:00", "11:00"),
                           plan.replace("10:00", "11:00"), originals={**originals, "source.json": altered})
    require(set(wrong) == {"source.json"}, "BS-001 common drift")
    print("PASS BS-001 originals and history")

    rounds = dispatch.expected()
    require(not fits(1, 1, False) and rounds["r2.json"]["可装"] is False, "BS-002 indivisible")
    require(fits(1, 2, False) and rounds["r3.json"]["B"] == dispatch.LATE, "BS-002 capacity")
    require(fits(1, 1, True), "BS-002 permission to split")
    print("PASS BS-002 capacity and split conditions")

    require(prices(4, "box") == (7920, 7840) and prices(5, "box") == (9900, 10100), "BS-003 boxes")
    require(prices(5, "order") == (9900, 9700) and prices(5, None) is None, "BS-003 fee basis")
    print("PASS BS-003 boundary and fee basis")

    raw = EXAMPLE.read_bytes()
    validate(raw)
    sample = json.loads(raw)
    encode = lambda changes: json.dumps({**sample, **changes}, ensure_ascii=False).encode()
    validate(encode({"related": None}))
    cases = [
        encode({"status": "approved"}), encode({"related": "BS-999"}), encode({"schema": True}),
        encode({"privacy": 1}), encode({"privacy": False}), encode({"trial": " "}),
        encode({"counter": sample["trial"]}), encode({"extra": "text"}),
        encode({"context": "client" + chr(64) + "example.invalid"}),
        encode({"method": "Z:" + "/sample/file"}), b'{"status":"pending",' + raw.lstrip()[1:],
        raw + b" " * LIMIT,
        encode({"counter": "\u200b\ufeff"}), encode({"trial": sample["counter"] + "\u2060"}),
        encode({"method": "1" + "38.0000.0000"}), encode({"context": "/mnt/" + "sample/data"}),
        encode({"trial": "/tmp/" + "draft.txt"}), encode({"counter": "..." + "\u200d"}),
    ]
    for i, case in enumerate(cases, 1):
        try:
            validate(case)
        except ValueError:
            continue
        raise ValueError(f"unexpected draft acceptance #{i}")
    print(f"PASS draft format: 2 valid, {len(cases)} rejected. No submissions or model calls.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--candidate", type=Path, help="check one local JSON draft without submitting")
    args = parser.parse_args()
    try:
        if args.candidate is None:
            self_test()
        else:
            with args.candidate.open("rb") as stream:
                validate(stream.read(LIMIT + 1))
            print("PASS format only. Pending human review. Nothing submitted.")
    except OSError:
        parser.exit(1, "Cannot read local input. Check the file and permissions.\n")
    except ValueError as exc:
        parser.exit(1, f"FAIL {exc}\n")


if __name__ == "__main__":
    main()
