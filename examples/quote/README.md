# 选对了供应商，还得退修吗？

[案例目录](../README.md) · [English](#english) · [回到首页看聊天版](../../README.md#一分钟试用)

用同一张模拟报价单，分别验推荐和金额。程序与验收用例由两位执行者依据同一份报价分别编写。复跑时使用本地 Python，无需调用模型。

**原报价**　甲每个 19.80 元包运。乙每个 18.60 元，默认每箱最多 4 个，每起算一箱收 4 元。另一个方案只改运费，每单收 4 元。每个采购量单独计算。

## 先跑五个

从[v0.3.1 源码包](https://github.com/Class-end/baishi-inn/releases/download/v0.3.1/baishi-inn-0.3.1-source.zip)解压，在能看见 `tests/` 的目录运行。使用 Python 3.9+ 标准库。v0.3.0 发布时还没有这个程序。

```sh
python examples/quote/quote.py 5
python examples/quote/quote.py 5 --mode order
```

```text
{"a":9900,"b":10100,"pick":"A"}
{"a":9900,"b":9700,"pick":"B"}
```

两行输出用**分**表示含运价。按箱买 5 个要开第二箱，乙为 93 + 8 = 101 元。按单收运费，乙为 93 + 4 = 97 元。再试 4 个，两种方式均选乙。试 10 个按箱，两家都是 198 元，返回 `tie`。

## 挑战验收

```sh
python tests/check_quote.py
python examples/quote/replay.py
```

第一条只检查[原程序](quote.py)。第二条[重演](replay.py)先检查原程序，再创建两份临时副本，各改一个地方。副本用完自动清理。人为错误只用于测试。

| 版本 | 5 个按箱时的乙价与推荐 | 通过项 | 结论 |
| --- | --- | ---: | --- |
| 原程序 | 101 元，甲 | 68/68 | 接收 |
| 将乙价少算 1 元 | 100 元，甲 | 63/68 | 退修，推荐没变 |
| 箱数向下取整 | 97 元，乙 | 49/68 | 退修，漏收第二箱运费 |

[检查器](../../tests/check_quote.py)用手算的预期值，分别核对两个金额、推荐、非法输入和命令行输出。重演必须确认函数和命令行都抓到了指定错价，且原件不变。最后出现 `PASS` 才算复现成功。检查器会导入并执行代码，只对可信的本地副本运行。

## 换你交给 Codex

```text
$baishi-inn 按上面的模拟报价，做一个 Python 报价工具。
只用标准库，把实现和验收交给不同执行者。
一人写 quote(qty, mode="box")，另一人按原单
另算预期，先准备用例，有可测版本后再运行。
mode 只收 box 或 order，数量须为正整数，拒绝布尔值。
非法输入抛 ValueError。返回 a 和 b 的整数分及
pick，取 A、B 或 tie。保留原单，列出复验依据。
只做模拟，不采购。
```

把本页的原报价同提示一起发出。对照 [BS-003 原例](../../skills/baishi-inn/references/experience.md)检查金额。不同客户端能否派发独立执行者，另看[客户端指南](../../docs/clients.md)。

## English

[Examples](../README.en.md) · [Try the chat version](../../README.en.md#try-the-handoff)

Use Python 3.9+ in the root of [the v0.3.1 source ZIP](https://github.com/Class-end/baishi-inn/releases/download/v0.3.1/baishi-inn-0.3.1-source.zip). The released v0.3.0 archives predate this exercise. A costs CNY 19.80 each delivered. B costs CNY 18.60 each plus 4 for every started box of four, or 4 once per order in the alternative scenario.

```sh
python examples/quote/quote.py 5
python examples/quote/quote.py 5 --mode order
python tests/check_quote.py
python examples/quote/replay.py
```

Amounts are in fen (CNY 0.01). Five items cost 9900 from A. B changes from 10100 to 9700, so the winner changes from A to B. Ten items by box tie at 19800.

The original passed 68/68 checks. The replay makes two deliberately flawed temporary copies. Undercharging by CNY 1 still picks A (63/68). Rounding the box count down wrongly picks B (49/68). Both API and CLI checks must identify each wrong amount and the original must stay intact. Only test trusted sources. This runs Python locally and does not exercise a model.
