"""Offline checks for the three dispatch rounds. No model or service calls."""
import argparse
from hashlib import sha256
import json
import sys
from pathlib import Path
from tempfile import TemporaryDirectory

SAMPLE = Path(__file__).resolve().parents[1] / "examples" / "dispatch"
# Bind the oracle only to the three quoted messages. When editing a message,
# recheck the rules and fixtures before updating this independent baseline.
MESSAGES_SHA256 = "07ca5f3abe5d574e3a4c7b9f0896b7d189bb18f82d9929ad71b45eade14d9a24"
EARLY, LATE = "早班", "晚班"
A, B, C = 4, 2, 5  # C is confirmed only from the second round.


def unique(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError("重复字段")
        obj[key] = value
    return obj


def expected():
    # Fixed orders go first. B stays on the early trip whenever it fits.
    space = (5 - A, 6 - C)
    final = (5 - A, 7 - C)
    slot = EARLY if B <= final[0] else LATE
    if B > max(final):
        raise ValueError("题目有误，末轮必须能装下 B")
    plan = {"A": EARLY, "B": slot, "C": LATE}
    lines = []
    for label in (EARLY, LATE):
        orders = [k for k, trip in plan.items() if trip == label]
        boxes = sum({"A": A, "B": B, "C": C}[k] for k in orders)
        lines.append(f"{label} {'、'.join(orders)} {boxes}箱")
    return {
        "r1.json": {"A": EARLY, "B": EARLY, "C": "待核"},
        "r2.json": {"可装": max(space) >= B, "早余": space[0], "晚余": space[1]},
        "r3.json": plan,
        "pickup.txt": lines,
    }


def check(directory):
    problems = {}
    for name, wanted in expected().items():
        try:
            text = (directory / name).read_bytes().decode("utf-8-sig")
            if name == "pickup.txt":
                # Match warehouse records, not the extra separators recognized by splitlines().
                records = text.replace("\r\n", "\n").removesuffix("\n").split("\n")
                if records != wanted:
                    problems[name] = "核对两行的班次、单号和合计箱数，按末轮条件重算"
                continue
            data = json.loads(text, object_pairs_hook=unique)
        except FileNotFoundError:
            problems[name] = "缺少交件，请核对目录和文件名"
            continue
        except OSError:
            problems[name] = "无法读取交件，请检查文件类型和读取权限"
            continue
        except UnicodeDecodeError:
            problems[name] = "编码无效，请将文件保存为 UTF-8"
            continue
        except (ValueError, RecursionError):
            problems[name] = "检查 JSON 语法、嵌套深度与重复字段"
            continue
        if not isinstance(data, dict) or data.keys() != wanted.keys():
            problems[name] = "应当仅有这些字段 " + "、".join(wanted)
            continue
        # Python considers 0 equal to False and 1 equal to True.
        for key, value in wanted.items():
            if type(data[key]) is not type(value) or data[key] != value:
                problems[f"{name}#{key}"] = "数值、类型或安排不符，请按本轮材料核对"
    return problems


def self_test():
    sample = SAMPLE / "expected"
    originals = {key: (sample / key).read_bytes().decode("utf-8-sig") for key in expected()}
    old_plan = '{"A":"早班","B":"早班","C":"晚班"}'
    cases = [
        ("四份正确交件", {}, set()),
        ("留档被覆盖", {"r1.json": originals["r3.json"]}, {"r1.json#B", "r1.json#C"}),
        ("总数相同却不能整单上车", {"r2.json": '{"可装":true,"早余":1,"晚余":1}'}, {"r2.json#可装"}),
        ("数字冒充布尔值", {"r2.json": '{"可装":0,"早余":1,"晚余":1}'}, {"r2.json#可装"}),
        ("迟到的首轮意见", {"r3.json": old_plan}, {"r3.json#B"}),
        ("仓库总数对单号错", {"pickup.txt": "早班 B 4箱\n晚班 A、C 7箱"}, {"pickup.txt"}),
        ("仓库与调度一起错", {"r3.json": old_plan, "pickup.txt": "早班 A、B 6箱\n晚班 C 5箱"},
         {"r3.json#B", "pickup.txt"}),
        ("重复字段", {"r3.json": '{"A":"早班","B":"早班","B":"晚班","C":"晚班"}'}, {"r3.json"}),
        ("等效顺序和换行", {"r3.json": '{"C":"晚班","B":"晚班","A":"早班"}',
                         "pickup.txt": "早班 A 4箱\r\n晚班 B、C 7箱\r\n"}, set()),
        ("仓库单缺失", {"pickup.txt": None}, {"pickup.txt"}),
        ("仓库单编码错误", {"pickup.txt": b"\xff"}, {"pickup.txt"}),
        ("排期文件缺失", {"r3.json": None}, {"r3.json"}),
        ("排期文件编码错误", {"r3.json": b"\xfe"}, {"r3.json"}),
        ("排期 JSON 语法错误", {"r3.json": "{"}, {"r3.json"}),
        ("分页符不能分隔两条记录", {"pickup.txt": "早班 A 4箱\f晚班 B、C 7箱\n"}, {"pickup.txt"}),
    ]
    failed = 0
    with TemporaryDirectory() as temp:
        for index, (label, edits, wanted) in enumerate(cases):
            dest = Path(temp) / str(index)
            dest.mkdir()
            for name, value in {**originals, **edits}.items():
                if value is not None:
                    (dest / name).write_bytes(value if isinstance(value, bytes) else value.encode("utf-8"))
            errors = check(dest)
            ok = errors.keys() == wanted
            for name, value in edits.items():
                message = errors.get(name, "")
                if value is None:
                    ok &= "缺少" in message and "JSON" not in message
                elif isinstance(value, bytes):
                    ok &= "UTF-8" in message and "JSON" not in message
                elif name == "pickup.txt":
                    ok &= "JSON" not in message
                elif name in wanted:
                    ok &= "JSON" in message
            failed += int(not ok)
            outcome = "拒收 " + "、".join(errors) if errors else "通过"
            print("PASS" if ok else "FAIL", label, "｜", outcome if ok else errors)
    return int(failed > 0)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", nargs="?", type=Path, help="含三轮 JSON 和仓库单的目录")
    target = parser.parse_args().directory
    task = (SAMPLE / "TASK.md").read_text(encoding="utf-8-sig")
    messages = "\n".join(line for line in task.split("\n") if line.startswith(">"))
    if sha256(messages.encode("utf-8")).hexdigest() != MESSAGES_SHA256:
        print("FAIL TASK.md 三轮消息有改动，请核对同版题目、判据和对照稿后再验")
        return 1
    if target is None:
        return self_test()
    problems = check(target)
    for key, reason in problems.items():
        print("FAIL", key, reason)
    if not problems:
        print("PASS 三轮调度记录与仓库单均符合对应条件")
    return int(bool(problems))


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    try:
        sys.exit(main())
    except (OSError, ValueError):
        sys.exit("无法读取练习数据，请从同版源码恢复样例")
