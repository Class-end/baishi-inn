"""只核对周末工坊样例。无参数自测，传目录时验收该目录的两份结果。"""

import argparse
import json
import sys
from pathlib import Path


SAMPLE = Path(__file__).resolve().parents[1] / "examples" / "workshop"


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


def check(source, notices, schedule):
    """两份结果分别对照报名记录，互不充当对方的依据。"""
    errors = {}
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


def self_test(source):
    text, plan = read_pair(SAMPLE / "expected")
    old_text, old_plan = read_pair(SAMPLE / "draft")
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
    failed = 0
    for label, notices, schedule, expected in cases:
        errors = check(source, notices, schedule)
        ok = errors.keys() == expected
        failed += int(not ok)
        outcome = "拒收 " + "、".join(errors) if errors else "通过"
        print("PASS" if ok else "FAIL", label, "｜", outcome)
    return int(failed > 0)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("directory", nargs="?", type=Path, help="待验收的结果目录")
    directory = parser.parse_args().directory
    source = json.loads((SAMPLE / "source.json").read_text(encoding="utf-8-sig"),
                        object_pairs_hook=unique_keys)
    if directory is None:
        return self_test(source)
    errors = check(source, *read_pair(directory))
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
