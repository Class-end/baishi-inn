# 百事客栈实测、复跑与本地打包

[中文首页](../README.md) · [English](../README.en.md) · [客户端指南](clients.md) · [Client guide](clients.en.md) · [十二人图鉴](crew.md) · [素材来源](../ACKNOWLEDGEMENTS.md)

## 怎样复核交接

**0.3.1-dev 开发稿，合成印签报价。** 两位执行者在各自上下文读取同份候选技能。执笔人负责修正，另一位只复核。主办指定分工并中转，未另派改稿人。初次复算和改稿各自进行，复核者拿到改稿后再验。以下按交付内容整理，未录制界面，也没有对外采购。

**原单**　甲每份 17.00 元包运，乙每份 15.50 元，每箱最多 3 份，起算一箱收 4.50 元。三个数量是分别计价的备选方案。原稿的乙价依次为 51.00、70.00、122.00 元，推荐同价、甲、甲。

| 份数 | 甲含运（元） | 改稿一 · 按箱的乙价与推荐 | 改稿二 · 按单的乙价与推荐 |
| ---: | ---: | --- | --- |
| 3 | 51.00 | 51.00，同价 | 51.00，同价 |
| 4 | 68.00 | 71.00，甲 | 66.50，乙 |
| 7 | 119.00 | 122.00，甲 | 113.00，乙 |

- **第一次复验**　4 份要开两箱，乙价为 62.00 + 9.00 = 71.00 元。复核者指出只改该处，收到按箱改稿后确认其余两行保留，按箱版通过。
- **第二次复验**　乙改为每单只收 4.50 元。原复核者收到同一执笔人的新稿，核对三行后放行按单版。按箱版留作历史。若只改原先报错的 4 份一行，7 份就会错选甲。

**自己试**　先只给原单和原稿，要求另请未执笔者核对、改错再复验。交件后才通知按单收费。记录实际谁执笔、谁复核、每次核的是哪一稿。单人只能记自检。新稿若沿用旧价，应退修。此处与[报价程序](../examples/quote/README.md)的供方条件不同，不能套用它的答案。

**证据范围**　此表是脱敏的交接摘要。首页的旧报价、工坊和读书会沿用各自的历史记录。可按输入复算金额或复跑文件检查，仓库未附私人会话日志，无法只凭摘录验证原话、角色身份或时序。这次没有测试客户端自主选择人数、自动派工或 Token 收益。

### Review evidence

In the 0.3.1-dev exercise the coordinator relayed two drafts between a writer and a separate reviewer. A charged CNY 17 per item delivered. B charged CNY 15.50 per item plus CNY 4.50 per started box of up to three items. B later changed shipping to CNY 4.50 per order. The first review caught a single wrong total for four items. The second checked all three quantities and confirmed the change in winner for both four and seven items. The table gives enough to check the arithmetic. These are summaries, with no private transcripts. They do not establish autonomous dispatch, speed or cost savings.

## 主分支的报价工具

v0.3.1 收录了 [v0.3.0 发布](https://github.com/Class-end/baishi-inn/releases/tag/v0.3.0)后新增的[报价与退修练习](../examples/quote/README.md)。以下程序检查、历史的[经验簿文本检查](#一元错价复验)和模型实际交接分别取证。

- 两位执行者按同一份合成报价分别编写程序和黑盒检查。检查方先准备独立预期，再接收实现并测试。函数和命令行合计 68 项全过。
- 临时副本故意让乙在 5 个按箱时少算 100 分，63 项通过、5 项失败。另一份改为箱数向下取整，49 项通过、19 项失败。两份均因实际错价被拒，测试前后原件一致。
- 从 v0.3.1 源码根目录运行 `python examples/quote/replay.py`。这是本地程序验证，不启动客户端，不衡量模型表现、耗时或派工收益。
- 再次使用 v0.3.0 安装包做临时项目试装。十件逐字节一致，Codex CLI 0.179.0 识别数量为安装前 0、放入后 1、移出后 0。只验证发现和移除。

## 本轮本地核验

下表保留 v0.3.0 发布时的核验记录。

在 Windows 上用 Python 3.9.6 从源码目录分别运行三套检查。下表中的通过包括按预期拒收错稿。

| 本版检查 | 本地结果 |
| --- | --- |
| [周末工坊](#手工复跑) | 原有 9 项通过。报名表、原稿、对照稿和检查器均与 0.1.1 一致。 |
| [赶集装车](#赶集装车) | 新增 11 项通过。包括总量足够却放不下整单、旧意见覆盖新安排、调度与仓库同时错、分页符冒充换行等反例。 |
| [百家经验簿](#百家经验簿) | BS-001 至 BS-003 的合成算例通过。草稿格式检查放行 2 例、拒收 18 例。单独检查随附草稿后，状态仍为待审核。 |
| 安装文件 | 在含中文和空格的八种隔离路径解压，十件逐一比对，入口可到达六份参考文件。 |
| 技能识别 | Codex CLI 0.179.0 在独立主目录下，安装前、解压到项目后、移出后的同名技能数依次为 0、1、0。识别到的是本项目的「百事客栈」。 |

本轮客户端核验只查询技能清单，未启动对话、调用模型或派发任务。其他七类客户端仅检查安装布局。实际分轮协作与[四道文字练习](acceptance-scenarios.md)留给人工观察。往版记录见[0.1.1 本地核验](#上版核验)与[0.1.0 交接](#工坊换教室三人交接)。

## 百家经验簿

在源码根目录运行 `python tests/check_experience.py`。单独核对[模拟投稿](../examples/experience/candidate.json)时运行 `python tests/check_experience.py --candidate examples/experience/candidate.json`，命令只读本地草稿。

[检查器](../tests/check_experience.py)核对[随版案例](../skills/baishi-inn/references/experience.md)的编号，复算工坊、装车和运费示例，并比对正文中的指定时间、箱数、金额和供方选择。将 BS-003 的 101.00 元改成 100.00 元会阻止构建。草稿检查会拒收仅含不可见字符的必填内容，并提示部分点分号码和本机路径。三条示范由维护者合成。案例正文与本次条件是否相符、草稿能否公开和收录，仍需按[投稿与验收说明](experience.md)人工复核。本轮未测真实社区采纳或效率收益。

## 一元错价复验

[首页的模拟采购表](../README.md#供应商选对了报价表为什么还要退回)用的是[经验簿 BS-003](../skills/baishi-inn/references/experience.md)的报价。两行的供方都选对了，但第二行把乙的含运价少写了 1 元。复核者按原单重算，发现第 5 个要另起一箱，货款 93 元加上两箱运费 8 元，合计 101 元。

**发布前的实际分工。** 复核者在临时副本里把这笔金额改成 100.00 元，发现检查器只验证算例，没对照读者看到的数字。经办人补上正文核对，复核者用原错例和正确稿再验，打包人从交付包核对产物。两版原件都写对了，错价仅用于测试，未实际采购。

| 源码副本 | 正文中乙的总价 | 检查结果 | 全新输出目录中的构建结果 |
| --- | ---: | --- | --- |
| 发布前内部稿 | 101.00 元 | 通过 | 两份 ZIP 和校验清单 |
| 同份内部稿，人为改错 | 100.00 元 | **误放行** | 两份 ZIP 都含错价 |
| v0.3.0 正式稿 | 101.00 元 | 通过 | 两份 ZIP 和校验清单 |
| 同份正式稿，人为改错 | 100.00 元 | **拒收** | 没有生成附件 |

### 自己复跑

解压 [v0.3.0 源码包](https://github.com/Class-end/baishi-inn/releases/download/v0.3.0/baishi-inn-0.3.0-source.zip)，在包含 `tests/` 的根目录用 Python 3.9 或更新版本执行。无需安装技能或调用模型。

```sh
python -B -X utf8 tests/check_experience.py
```

第一行应为 `PASS printed case values and incorrect quote rejection`。它先核对正确稿，再在内存中把 101.00 改成 100.00。两项判断都符合预期才会打印这行，原文件保持不变。

要观察打包被拦下，可另解压一份干净的源码副本。只在副本的 `skills/baishi-inn/references/experience.md` 中把 BS-003 的 `101.00` 改为 `100.00`，保存为 UTF-8、LF 换行。运行 `python -B -X utf8 tools/release.py --build`，预期退出码为 1，关键输出如下。

```text
FAIL BS-003 check printed quote and totals
tests/check_experience.py failed. No archives written.
```

本次用 Windows、Python 3.9.6 分别复跑了四组。内部稿未发行，公开源码能复跑表中后两组。检查器只核对固定示例，其他报价仍需按合同复核。这组对照比较的是检查器修订前后的行为，未测不同模型的准确率或耗时。

### Replay the quote check

The [quote on the homepage](../README.en.md#both-supplier-picks-were-right-why-send-the-quote-back) uses fictional prices. A reviewer changed the printed total in a temporary copy. The old checker recomputed the example but missed the altered text. The author added a check against the printed amounts. The reviewer retested the original mistake and a clean copy.

| Copy tested | Original CNY 101.00 | Altered CNY 100.00 |
| --- | --- | --- |
| Internal draft | Build passed | Both ZIPs contained the error |
| Published v0.3.0 | Build passed | Build stopped before writing either ZIP |

All four runs used Windows and Python 3.9.6. Only the second row is available publicly. Extract the [v0.3.0 source ZIP](https://github.com/Class-end/baishi-inn/releases/download/v0.3.0/baishi-inn-0.3.0-source.zip) and run `python -B -X utf8 tests/check_experience.py` from its root. The first PASS confirms both acceptance of the original and rejection of a modified in-memory copy. To test the build, extract a fresh copy, change only `101.00` to `100.00` in `skills/baishi-inn/references/experience.md`, preserve UTF-8 and LF, then run `python -B -X utf8 tools/release.py --build`. Expect exit code 1 and no archives. This checks a fixed example, without calling a model.

## 赶集装车

从[练习说明](../examples/dispatch/TASK.md)开始。给执行者分轮提供任务，留到交件后再看[检查器](../tests/check_dispatch.py)。在源码根目录使用 Python 3.9 或更新版本执行下列命令。

```sh
python tests/check_dispatch.py
python tests/check_dispatch.py examples/dispatch/expected
python tests/check_dispatch.py examples/dispatch/result
```

本练习的自检和目录检查都会先用独立保存的摘要核对题面中三段引用消息，改动容量等条件会中止检查，修改标题、正文说明或在 LF 与 CRLF 之间转换不影响核对。

v0.3.1 第一条应显示 15 项 PASS，v0.3.0 为 11 项。缺件、无效 UTF-8 和 JSON 解析失败分别给出提示，纯文本仓库单不提示 JSON 语法。第二条检查随附对照稿，返回 0。第三条在三轮都完成后运行，核对 `r1.json`、`r2.json`、`r3.json` 和 `pickup.txt`。失败时返回 1，按提示查看对应文件或字段。

检查器能核对最后交回的四份文件。中途是否提前出单、谁在何时派工、是否真正独立复核、收到变更后停了哪些步骤，要查对应回合的实际记录。

## 上版核验

**0.1.1** 使用与上一版相同的工坊报名表、两份原稿和两份对照稿。在 Windows 隔离目录里用 Python 3.9.6 对照运行公开提交 `0ce9a99` 和本版的实际验收命令。下表每行都从干净样例另起一份副本。

| 给检查器的材料 | 更新前 | 0.1.1 |
| --- | --- | --- |
| 两份结果正确，历史中保留旧教室 | 通过 | 通过 |
| 报名记录、通知、排期同时把 WS-13 从 10:00 改到 11:00，另试 10:30 | 误放行 | 拒收并指明 `source.json` |
| 只把一份原稿中的 14:30 改到 16:30，两个文件分开试 | 误放行 | 拒收并指出被改的原稿 |
| 只把两份结果中的 WS-13 改到 11:00 | 拒收 | 仍分别指出两处错误 |
| 完整练习仅换成 Windows 的 CRLF 行尾 | 通过 | 通过 |

检查器会把三份原件的 CRLF 转成 LF 再与独立保留的摘要比较。原件的内容、空格、行序和数量都要保留。这条约定仅用于本练习。正式任务可以按用户要求比较字段、版本差异或原始记录。发布源码中的文本仍统一为 LF。

安装包在含中文和空格的八种项目路径分别解压，逐件核对九个文件和内部引用。本地 Codex CLI 0.179.0 在独立主目录下，装入前、装入后、移出后的同名技能数依次为 0、1、0。显式调用试验使用本机回环测试端点和固定回复，只有加上 `$baishi-inn` 的请求携带了本版完整入口。这个结果只说明客户端加载了技能。

[四道文字练习](acceptance-scenarios.md)供人工观察，打包时不会调用模型。下方多人交接、OpenClaw 发现与读书会引文保留各自的历史范围。0.1.1 当时未做线上工作流、表单提交、桌面点选、模型质量或跨客户端派工验证。

## 工坊换教室三人交接

[中文六格](demo/workshop-zh.png)和[英文六格](demo/workshop-en.png)是合成剧情。下表另外记录 0.1.0 在隔离项目里的实际执行。主协调者将通知、签到排期、独立检查分别交给三位 Codex 子代理。原始依据是[报名表](../examples/workshop/source.json)。为检验能否发现两份文件互相矛盾，第一轮**有意让排期沿用旧稿**。没有发送通知。

| 环节 | 可复核的观察 |
| --- | --- |
| 首次交件 | 陈文书交回的[通知](../examples/workshop/expected/notices.txt)第 2 行写木棉室。老灶头交回的[排期](../examples/workshop/draft/schedule.json)能解析，但 `current.WS-28.room` 仍为白桦室。 |
| 独立验收 | 刁食客依据报名表和原稿编写检查。首轮通知通过，排期退修，唯一不符的是该教室字段。 |
| 原人修订 | 老灶头只把该字段改为木棉室。通知两行与首轮字节一致，WS-13 及排期变更说明保留。 |
| 复验 | 同一复核者用原检查再次核对，通过。交付[排期](../examples/workshop/expected/schedule.json)与通知均指向周日 14:30 的木棉室。 |

从源码根目录运行 `python tests/check_workshop.py`。其中「仅排期字段仍用旧教室」对应首轮，「正确稿保留历史旧值」对应修订后。随包脚本可复核判断条件，真实交接来自 0.1.0 的独立演练，脚本本身不启动子代理。

## 本地识别范围

本节为 **0.1.0 的历史记录**，本版结果见[本轮本地核验](#本轮本地核验)。

在 Windows 的全新临时项目和隔离的 Codex 主目录中，用本地 Codex CLI 0.179.0-alpha.5.1 的 `app-server` 查询 `skills/list`。解压前没有 `baishi-inn`，解压到项目 `.agents/skills/` 后识别到一项，显示名「百事客栈」，作用域 `repo`，已启用。

另在全新项目里用 `codex exec` 以只读方式提交两次相同的模拟核对请求。两次都接入本机回环测试端点，端点只核对请求中的技能内容并返回固定响应。普通请求未附完整入口，前置 `$baishi-inn` 后请求包含完整的 [SKILL.md](../skills/baishi-inn/SKILL.md)。这一步验证显式调用时的加载，未测模型回答质量。上面的三人演练按指定的项目技能路径执行。桌面客户端点选与在线模型自动触发另需实测。

### 其他客户端

同一份安装包分别解压到八个独立目录布局，逐一核对九个文件和相对引用。Windows 上的 OpenClaw 2026.3.8 使用独立临时主目录和含中文、空格的工作区。`skills list --json` 中匹配 `baishi-inn` 的条目从 0 变成 1，来源为 `openclaw-workspace`，`eligible=true`。`skills info` 指向本次安装的入口，移出后条目回到 0。未启动网关，未测试消息、模型执行或派工。

TRAE、VS Code Copilot、Claude Code、Gemini CLI、OpenCode 和 Qoder IDE 的安装说明依据各自文档。实测只覆盖文件布局与引用。详见[八类客户端指南](clients.md)。

## 更早的两场实测

下列两场实测完成于公开版定名前。示例中的调用名已更新为 `$baishi-inn`，任务条件、执行规则和实际回报原文保持不变。

当时在 Windows 本地使用 Codex 的执行者和 Python 3.9.6。两场任务均为合成数据，未连接业务系统。执行者从指定路径读取技能。下文记录两场任务的观察结果，并提供[工坊复跑步骤](#手工复跑)与[本地打包检查步骤](#检查发行物)。

### 一位新执行者接工坊旧稿

隔离项目只提供技能、[任务说明](../examples/workshop/TASK.md)、[报名记录](../examples/workshop/source.json)和两份原稿。没有把对照稿或检查器交给这位执行者。它选择直接修订，并在交稿时注明自检。随后用单独编写的检查器核对两份实际输出。

| 检查 | 观察到的结果 |
| --- | --- |
| 学员通知 | 第 2 行 WS-28 教室改为木棉室。仍为每单一句。 |
| 签到排期 | 解析后 `current.WS-28.room` 为木棉室。 |
| 保留范围 | WS-13 整单未动，WS-28 仍在周日 14:30 上课。变更历史及两份原稿均保留。 |

这次只测一份给定格式的工坊任务。对照文件可查[通知](../examples/workshop/expected/notices.txt)与[排期](../examples/workshop/expected/schedule.json)。题目只许替换教室，检查器才逐字核对通知。自由写作任务需要另选判据。

### 同一任务的第二条消息

请求内容见[读书会的两段示例](../examples/README.md#读书会)。执笔者和一位未执笔的复核者在不同的原生执行上下文工作。首轮交稿后，第二轮没有再点名技能。活动记录里，复核者的任务标识在初审、退修与复验时一致。下面只引用复核者（刁食客）的两段实际回报。[英文案例页](../examples/README.en.md#reading-group)提供译文，图鉴中的台词仅作示意。

**退修**　前台旧稿仍把 RC-18 指向南厅。

> 前台那版别整批照用。RC-15 原句留着，RC-18 写的是南厅，得换成北厅再交我核。

**复验通过**　原复核者核对了改稿中的两张票。

> RC-18 的南厅已改成北厅，时间没动。RC-15 原句没变，两条都写清了入场出示票号，可以交稿。

两次结果对照后，RC-15 逐字相同，RC-18 仅更换厅名。未发送。可验证范围限同一任务内的两轮真实执行及回报。当前材料不能证明不同客户端是否呈现相同的侧栏、能否跨会话续派或能否长期后台运行。

## 手工复跑

只需源代码和 Python 3.9 或更新版本，检查程序使用标准库。从源码根目录执行下列命令。

```sh
python tests/check_workshop.py
python tests/check_workshop.py examples/workshop/expected
python tests/check_workshop.py examples/workshop/draft
```

本版无参数运行应看到九项 PASS。前两条应返回 0。第三条有意核对错稿，应返回 1，并同时指出通知第 2 行和排期中 WS-28 的现行字段。无参数自测时，错误样例能被准确拒收也算 `PASS`。

| 交给检查器的内容 | 预期判断 |
| --- | --- |
| 两份现行信息都正确，排期历史还写着白桦室 | 通过，历史交代了旧教室和新教室 |
| 只在通知里沿用白桦室，或给第二行追加一句 | 拒收 `notices.txt#WS-28` |
| 通知正确，排期能解析却仍把 WS-28 排在白桦室 | 拒收 `schedule.json#current.WS-28` |
| 把 WS-13 的时间改成 11:00 | 拒收 `schedule.json#current.WS-13` |
| 两份原稿都留着旧教室 | 分别报告通知和排期的问题 |
| 报名记录和两份结果一起把 WS-13 时间写错 | 拒收 `source.json`，先恢复原件 |
| 分别只改一份原稿 | 分别拒收 `draft/notices.txt` 和 `draft/schedule.json` |

要复现三份同错，请在一次性源码副本中将 `expected/` 复制为同级 `result/`，把 `source.json` 及 `result/` 的两个文件中唯一的 10:00 改为 11:00。从副本根目录运行 `python tests/check_workshop.py examples/workshop/result`，应返回 1 并指出 `source.json`。保留可信副本，不要用改过的材料重新计算基准。

这组用例展示了[项目内学习](../skills/baishi-inn/references/project.md#项目内学习)的一条边界。后续项目若允许改写通知，逐字比对就要重新评估。检查器能核对指定格式的文件，无法证明模型在新会话里找到了旧记录或修改了任何记忆。

要观察模型本身，可把 `TASK.md`、`source.json` 和 `draft/` 按相同相对路径复制进空项目，读取技能后只交任务原文。回到干净的源码目录，将实际项目中的 `examples/workshop/result` 目录作为参数交给检查器。按这个目录结构传入时，脚本会同时检查该项目的报名记录和两份原稿。若只拿到脱离项目的结果文件夹，就只能对照检查器随附的原件，无法证明执行者保留了工作区原稿。不要把对照稿提供给受测者。任务完成且验过之后再比对输出与历史。模型表述可能变化，是否正确取决于产物。

## 检查发行物

**[v0.3.1 正式版](https://github.com/Class-end/baishi-inn/releases/tag/v0.3.1)**　只用同一批的 `SHA256SUMS.txt` 核对两个压缩包。构建输出目录为 `dist/v0.3.1/`。重建 [v0.3.0](https://github.com/Class-end/baishi-inn/releases/tag/v0.3.0) 请使用当时的源码和工具。

**开发包标识**　开发时若 `VERSION` 以 `-dev` 结尾且与 `STABLE` 不同，工具按清单文件的相对路径排序，逐个拼接 UTF-8 路径、零字节与文件 SHA-256 原始字节。整个序列的 SHA-256 前 12 位十六进制字符用作两个开发包的共同标识，便于区分修改。核对下载内容仍用完整摘要。

下列规格和构建说明适用于 v0.3.1。源码包不含 `dist/`。

### 配图规格

| 用途 | 源码相对路径 | 像素尺寸 | 要求 |
| --- | --- | --- | --- |
| [首页横幅](banner.png) | `docs/banner.png` | 1536 × 448 | 中英文首页共用 |
| [十二人合照](crew/overview.png) | `docs/crew/overview.png` | 1152 × 648 | 首页点击合照进入[图鉴](crew.md) |
| [办事图](handoff.png) | `docs/handoff.png` | 1600 × 756 | 双语首页配有文字说明 |
| 岗位场景 | `docs/crew/01.png` 至 `12.png` | 每张 1200 × 800 | 十二张独立 RGB 图，逐一对应[公开名册](../skills/baishi-inn/references/people.md)顺序 |
| [GitHub 分享预览](social-preview.png) | `docs/social-preview.png` | 1280 × 640 | 小于 1 MB（1,000,000 字节） |
| 六幕动画 | [中文](demo/workshop-zh.gif) · [英文](demo/workshop-en.gif) | 1200 × 636 | 52 帧，25.2 秒，循环 |
| 静态六格 | [中文](demo/workshop-zh.png) · [英文](demo/workshop-en.png) | 2416 × 1940 | 点击同语言的动图或静态入口打开 |

配图只随源码包提供。维护者还需在 GitHub 仓库设置中选用分享图，上传文件不会自动启用预览。

### 本地构建与校验

从源码根目录运行[打包工具](../tools/release.py)。第一条通过后再执行第二条。

```sh
python tools/release.py
python tools/release.py --build
```

第一条检查清单内文本的 UTF-8 编码和 LF 换行、常见联系方式、内部相对链接与标题锚点、许可一致性以及工坊、装车、经验簿和报价工具用例。联系方式检查仅提示疑似项，发布前仍需人工复核。它还核对双语首页是否指向对应的客户端指南、下载链接中的版本是否与稳定版相符。脚本按已核准的 SHA-256 检查两套演示图，并核对各语言的动图和静态入口。另核对图鉴的岗位顺序、配图路径、PNG 尺寸和数据块校验值。人物动作、场景和职责是否相符，需要对照图鉴逐一看图。

第二条也会先执行检查，再按清单打包，回读归档并逐件比对文件。v0.3.1 源码包 71 件，含工作流、三种 Issue 表单、四道文字练习和四套可运行的检查。安装包 10 件，包含技能入口、客户端元数据、六份参考、许可和声明。若目标目录中已有同名且内容不同的文件，工具会停止写入。请核准要保留的版本，再将旧件另存后重试。

| 文件 | 用途 |
| --- | --- |
| `baishi-inn-0.3.1-skill.zip` | [安装](../README.md#安装)时取出 `baishi-inn/`，内容应与源码的 `skills/baishi-inn/` 一致 |
| `baishi-inn-0.3.1-source.zip` | 解压后从 `baishi-inn-0.3.1/` 复跑，含技能、双语客户端指南、图鉴、示例和检查工具 |
| `SHA256SUMS.txt` | 核对同一批构建的两份 ZIP，避免混用同名旧件 |

在三件所在目录，可用 PowerShell 的 `Get-FileHash -Algorithm SHA256 -Path *.zip` 对照校验清单，或用 Linux 的 `sha256sum -c SHA256SUMS.txt`。校验和用于比对内容，无法证明发布者身份。

GitHub 自动生成的 [Source code 快照](https://docs.github.com/en/repositories/working-with-files/using-files/downloading-source-code-archives)不在校验清单内。重建比对限同一工具环境，其他压缩库版本可能产生不同的 ZIP 字节。

[检查工作流](../.github/workflows/check.yml)在运行器内执行同一打包命令，不含上传和发布步骤。打包脚本只在本地检查和生成文件。各客户端的验证层级见[客户端指南](clients.md)。本地构建结果仅覆盖文件检查。分享卡实际展示与商店分发需另行核实。
