![BAISHI INN · 百事客栈。一声招呼，百事可托。大掌柜居中持单，抬手派活。豆堂倌迈步回头听令，老灶头、铁账房、刁食客和陈文书各就各位。](docs/banner.png)

# 百事客栈 · Baishi Inn

[![Check Baishi Inn](https://github.com/Class-end/baishi-inn/actions/workflows/check.yml/badge.svg?branch=main)](https://github.com/Class-end/baishi-inn/actions/workflows/check.yml)　[English](README.en.md) · [MIT](LICENSE) · [版本记录](CHANGELOG.md)

**给 Codex 的中文多智能体协作 Skill。** 交代目标和要求，小事大掌柜直接办。客户端支持派工时，可请另一位执行者对照原单独立验收，发现差错交回修正、复验。只有一位执行者时会标明自检和待复核项。

**[下载 v0.3.1 安装包](https://github.com/Class-end/baishi-inn/releases/download/v0.3.1/baishi-inn-0.3.1-skill.zip)**　[一分钟试用](#一分钟试用) · [挑个案例](examples/README.md) · [十二人图鉴](#十二人图鉴) · [八类客户端](docs/clients.md)

## 安装

解压后先核对 [NOTICE](skills/baishi-inn/NOTICE) 首行的版本号 **0.3.1**。升级时先把旧版移出技能目录，同一项目只保留一份。

1. 解压安装包，把整个 `baishi-inn/` 放进 Codex 项目的 `.agents/skills/` 目录。无需 Python。
2. 确认入口为 `.agents/skills/baishi-inn/SKILL.md`。打开该项目，在对话里输入 `$baishi-inn` 选中技能。

[安装、更新与排查](docs/clients.md) · [核对发布包](docs/validation.md#检查发行物) · [直接看技能规则](skills/baishi-inn/SKILL.md)

## 一分钟试用

在 Codex 里发这段，看看复核者会不会发现推荐没错、账却少算了。

```text
$baishi-inn 请核对模拟报价。
只在聊天里演练，不下单、不发送。
甲每个 19.80 元包运。
乙每个 18.60 元，每箱最多 4 个。
每箱运费 4 元，不满一箱也算一箱。
草稿写着买 4 个选乙，乙共 78.40 元。
买 5 个选甲，乙共 100.00 元。
请另一位执行者按报价独立复算。
错处退修后复验，交回两行，
写清两家含运总价和推荐。
```

## 供应商选对了，报价表为什么还要退回？

**第 5 个得另开一箱。** 乙的货款是 93 元，两箱运费 8 元。只看推荐，两行都能过，账上却少了 1 元。

| 数量 | 甲含运 | 乙含运 | 推荐 |
| --- | ---: | ---: | --- |
| 4 个 | 79.20 元 | 78.40 元 | 乙 |
| 5 个 | 99.00 元 | **101.00 元** | 甲 |

**刁食客 → 经办人**（[维护者摘录，查看这笔报价](docs/validation.md#一元错价复验)）

> 第五个得另起一箱，乙家货款 93 元，加两箱运费 8 元，合计 101 元。选甲没错，账少算了一元，改完把这行递回来。

**复验通过。** 经办人只改了第二行的乙价。刁食客按原报价复验，大掌柜保留两行推荐。

接着发 **“乙改为每笔订单只收 4 元运费，两个数量分别核算，哪一行要改选？”** 现在 5 个选乙，花 97 元，比甲省 2 元。4 个的结果保持不变。

[看完整两轮提示词](examples/README.md#采购核价) · [用 Python 复现两种错误](examples/quote/README.md) · [核对原算例](docs/validation.md#一元错价复验) · [看交接复测](docs/validation.md#怎样复核交接)

## 客栈怎么办事

[![大掌柜接单分工，老灶头编写程序，刁食客独立验收，退回原作者修改后再验，王库头核对交件。](docs/handoff.png)](docs/handoff.png)

这是一次开发任务的交接示意。老灶头写程序时，刁食客就能按原报价准备测试。程序交来才开测，未通过的交回老灶头。最终由掌柜核对成品和复验结果。

**独立复核需要另一位实际执行者。** 客户端只有一个执行者时，掌柜标明自检，列出仍待独立复核的部分。[查看协作边界](skills/baishi-inn/references/host.md)

<details>
<summary><strong>看 25 秒工坊演示</strong> · 通知已改，为什么学员还会走错教室？</summary>

[![工坊换教室六幕图示。刁食客发现签到排期仍写白桦室，退回老灶头修正，复验两份稿件后大掌柜交稿。点击看静态六格。](docs/demo/workshop-zh.gif)](docs/demo/workshop-zh.png)

[查看静态六格大图](docs/demo/workshop-zh.png) · [打开工坊原单](examples/workshop/source.json) · [查实测交接](docs/validation.md#工坊换教室三人交接)

动画用合成对白演示通知和签到排期怎么分别验收，未录制客户端。两份稿件均未外发。

</details>

## 换一道题

- **只改一条通知**　[读书会换厅](examples/README.md#读书会)里，怎样保住另一张票的正确原稿？
- **写程序、验结果**　[报价工具](examples/quote/README.md)有 68 项检查，两份故意改错的副本分别能躲过多少项？
- **判断方案能不能用**　[赶集装车](examples/dispatch/TASK.md)里，车能装 11 箱，为什么 11 箱货还装不下？
- **考考掌柜**　[四道短题](docs/acceptance-scenarios.md)覆盖逐单错配、需求撤回、证据冲突和旧经验的适用范围。

## 十二人图鉴

[![百事客栈十二人合照，点击进入岗位图鉴](docs/crew/overview.png)](docs/crew.md)

[翻看十二人的工作场景](docs/crew.md)。人物帮你看懂谁接手、谁复核。每单按需分工，人数和并发由任务与客户端能力决定。

## 项目内学习

上回用过按箱计价，这回先核对新报价。保留适用条件、反例和验证办法，下一次从项目里找到依据再用。[百家经验簿](docs/experience.md)附三条合成示范，社区投稿需经审核。技能不会自动上传项目记录。

## 已知限制与常见问题

**找不到技能？** 先查目录是否多套一层、是否打开同一项目，按[客户端指南](docs/clients.md)检查旧副本。识别技能与能否启动多个执行者要分别验证。

**哪里下载案例？** [`baishi-inn-0.3.1-source.zip`](https://github.com/Class-end/baishi-inn/releases/download/v0.3.1/baishi-inn-0.3.1-source.zip) 包含全部练习、报价程序和检查器。上方安装包只含技能运行文件。

## 参与项目

[贡献指南](CONTRIBUTING.md) · [路线图](ROADMAP.md) · [实测与复跑](docs/validation.md) · [MIT 许可](LICENSE)

感谢大冰的「一人成队」等项目。详见[方法与素材来源](ACKNOWLEDGEMENTS.md)与[随包声明](skills/baishi-inn/NOTICE)。
