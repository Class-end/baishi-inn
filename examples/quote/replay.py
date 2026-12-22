"""Replay the two deliberate errors against the independent checks, locally."""

from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory


HERE = Path(__file__).resolve().parent
SCRIPT = HERE / "quote.py"
CHECK = HERE.parents[1] / "tests" / "check_quote.py"


def run(name, path, wrong=None):
    result = subprocess.run(
        [sys.executable, "-B", "-X", "utf8", str(CHECK), str(path)],
        capture_output=True, encoding="utf-8", timeout=60,
    )
    print(f"{name}: {result.stdout.strip()}", flush=True)
    if wrong is None:
        result.check_returncode()
        return
    reason = f"b: expected 10100, got {wrong}"
    failures = [line for line in result.stderr.splitlines() if reason in line]
    if (result.returncode != 1 or not any(line.startswith("FAIL quote(5)") for line in failures)
            or not any(line.startswith("FAIL CLI 5:") for line in failures)):
        raise RuntimeError(f"Expected both API and CLI to catch {reason}\n{result.stderr}")
    print(f"  Rejected by API and CLI checks ({reason})")


def main():
    original = SCRIPT.read_bytes()
    text = original.decode("utf-8")
    run("Original", SCRIPT)
    cases = (
        ("One yuan short", "400 * charges",
         "400 * charges - (100 if qty == 5 and mode == 'box' else 0)", 10000),
        ("Rounded down", "(qty + 3) // 4", "qty // 4", 9700),
    )
    with TemporaryDirectory(prefix="baishi-quote-") as folder:
        for i, (name, target, replacement, wrong) in enumerate(cases):
            if text.count(target) != 1:
                raise RuntimeError(f"Update the exercise for this version of quote.py: {target}")
            path = Path(folder) / f"case_{i}.py"
            path.write_bytes(text.replace(target, replacement).encode("utf-8"))
            run(name, path, wrong)
    if SCRIPT.read_bytes() != original:
        raise RuntimeError("quote.py changed during the replay")
    print("PASS Original unchanged. Both deliberate errors caught.")


if __name__ == "__main__":
    main()
