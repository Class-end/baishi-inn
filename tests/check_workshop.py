"""只核对周末工坊样例。无参数自测，传目录时验收该目录的两份结果。"""

import argparse
from hashlib import sha256
import json
import sys
from pathlib import Path


SAMPLE = Path(__file__).resolve().parents[1] / "examples" / "workshop"
# 本题要求保留三份原件。基准来自已核准的练习版本，不能从待验目录重新生成。
ORIGINALS = {
    "source.json": "6acec2c19a740a3be8eec14df646f43b5ecc4dd6c610adee67a0c21e532e0e6f",
    "draft/notices.txt": "db869cadaf0789091e9bbef7c3cbc1e3484515ad2577d0ee7b1b802ca9aa3291",
    "draft/schedule.json": "96a48577adc7884b6ac69f5cce7e852eeb596c446b14877a3c53d979539926b9",
}


def read_originals(root):
    # 只折叠 Windows 行尾，不改正文、空格、顺序或行数。
    return {name: (root / name).read_bytes().replace(b"\r\n", b"\n") for name in ORIGINALS}


def original_errors(files):
    return {name: "练习原件与基准不符，请从干净的同版源码恢复后重验"
            for name, digest in ORIGINALS.items() if sha256(files[name]).hexdigest() != digest}


def unique_keys(pairs):
    result = {}
    for key, value in pairs:
        if key in result:
            raise ValueError(f"JSON 键重复 {key}")
        result[key] = value
    return result


def read_pair(directory):
    return tuple((directory / name).read_text(encoding="utf-8-sig")
                 for name in ("notices.txt", "schedule.json"))


def check(source, notices, schedule, *, originals=None):
    """先确认原件未变，再分别核对两份结果。"""
    files = read_originals(SAMPLE) if originals is None else originals
    errors = original_errors(files)
    if errors:
        return errors
    if source != json.loads(files["source.json"], object_pairs_hook=unique_keys):
        return {"source.json": "传入的报名记录与原件不符"}
    current = {}
    lines = notices.splitlines()
    if len(lines) != len(source["confirmed"]):
        errors["notices.txt"] = "每单须占一行，行数与报名单数不符"
    for index, row in enumerate(source["confirmed"]):
        ticket = row["id"]
        current[ticket] = {k: row[k] for k in ("day", "time", "room")}
        # 本题只允许改教室，核对整行也能拦住多写的一句。
        sentence = "请于{day} {time} 到{room}报到，并出示报名号 {id}。".format(**row)
        if index >= len(lines) or lines[index] != sentence:
            errors[f"notices.txt#{ticket}"] = f"第 {index + 1} 行应为「{sentence}」"

    try:
        data = json.loads(schedule, object_pairs_hook=unique_keys)
    except ValueError as exc:
        errors["schedule.json"] = f"解析失败，{exc}"
        return errors
    if not isinstance(data, dict) or set(data) != {"current", "history"}:
        errors["schedule.json"] = "顶层应恰有 current 和 history"
        return errors
    rows = data["current"]
    if not isinstance(rows, dict) or rows.keys() != current.keys():
        errors["schedule.json#current"] = "报名号集合有误"
    else:
        for ticket, fields in current.items():
            if rows[ticket] != fields:
                expected = json.dumps(fields, ensure_ascii=False)
                errors[f"schedule.json#current.{ticket}"] = f"应为 {expected}"
    change = source["change"]
    ticket = change["id"]
    history = f"{ticket} 的教室由{change['previous_room']}改为{current[ticket]['room']}。"
    if data["history"] != [history]:
        errors["schedule.json#history"] = "未保留原变更说明"
    return errors


def self_test(originals):
    text, plan = read_pair(SAMPLE / "expected")
    old_text = originals["draft/notices.txt"].decode("utf-8")
    old_plan = originals["draft/schedule.json"].decode("utf-8")
    extra = text.rstrip("\n") + "请再次核对报名号。"
    changed = json.loads(plan)
    changed["current"]["WS-13"]["time"] = "11:00"
    notice = "notices.txt#WS-28"
    room = "schedule.json#current.WS-28"
    cases = [
        ("正确稿保留历史旧值", text, plan, set()),
        ("仅通知仍用旧教室", old_text, plan, {notice}),
        ("仅排期字段仍用旧教室", text, old_plan, {room}),
        ("通知追加第二句", extra, plan, {notice}),
        ("误改未换教室的场次", text, json.dumps(changed), {"schedule.json#current.WS-13"}),
        ("两份原稿分别报错", old_text, old_plan, {notice, room}),
    ]
    # 增量用例在内存里改副本，走和实际交稿相同的核验入口。
    tampered = {name: data.replace(b"10:00", b"11:00") for name, data in originals.items()}
    trials = [(label, originals, n, s, keys) for label, n, s, keys in cases]
    trials.append(("报名记录、通知和排期同时改错 WS-13",
                   {**originals, "source.json": tampered["source.json"]},
                   text.replace("10:00", "11:00"), plan.replace("10:00", "11:00"),
                   {"source.json"}))
    for name in ("draft/notices.txt", "draft/schedule.json"):
        trials.append(("仅改原稿 " + name, {**originals, name: tampered[name]}, text, plan, {name}))
    failed = 0
    for label, files, notices, schedule, expected in trials:
        record = json.loads(files["source.json"], object_pairs_hook=unique_keys)
        errors = check(record, notices, schedule, originals=files)
        ok = errors.keys() == expected
        failed += int(not ok)
        outcome = "拒收 " + "、".join(errors) if errors else "通过"
        print("PASS" if ok else "FAIL", label, "｜", outcome)
    return int(failed > 0)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", nargs="?", type=Path, help="待验收的结果目录")
    directory = parser.parse_args().directory
    originals = read_originals(SAMPLE)
    errors = original_errors(originals)
    if not errors and directory is None:
        return self_test(originals)
    if not errors:
        # 使用另一份完整工坊练习时，连同实际作答位置的原件一起验。
        sibling = directory.resolve().parent
        if sibling != SAMPLE and sibling.match("examples/workshop"):
            errors = original_errors(read_originals(sibling))
    if not errors:
        source = json.loads(originals["source.json"], object_pairs_hook=unique_keys)
        errors = check(source, *read_pair(directory), originals=originals)
    for location, error in errors.items():
        print("FAIL", location, error)
    if not errors:
        print("PASS 两份结果都与报名记录一致，历史说明已保留")
    return int(bool(errors))


if __name__ == "__main__":
    # 让本地终端与自动化捕获的中文结果使用相同编码。
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
    try:
        sys.exit(main())
    except (OSError, ValueError) as exc:
        sys.exit(f"无法读取样例或结果，{exc}")
