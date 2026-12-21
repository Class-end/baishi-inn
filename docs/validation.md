# 百事客栈 0.1.0 实测、复跑与本地打包

[中文首页](../README.md) · [English](../README.en.md) · [客户端指南](clients.md) · [Client guide](clients.en.md) · [十二人图鉴](crew.md) · [素材来源](../ACKNOWLEDGEMENTS.md)

## 工坊换教室三人交接

[中文六格](demo/workshop-zh.png)和[英文六格](demo/workshop-en.png)是合成剧情。下表另外记录 0.1.0 在隔离项目里的实际执行。主协调者将通知、签到排期、独立检查分别交给三位 Codex 子代理。原始依据是[报名表](../examples/workshop/source.json)。为检验能否发现两份文件互相矛盾，第一轮**有意让排期沿用旧稿**。没有发送通知。

| 环节 | 可复核的观察 |
| --- | --- |
| 首次交件 | 陈文书交回的[通知](../examples/workshop/expected/notices.txt)第 2 行写木棉室。老灶头交回的[排期](../examples/workshop/draft/schedule.json)能解析，但 `current.WS-28.room` 仍为白桦室。 |
| 独立验收 | 刁食客依据报名表和原稿编写检查。首轮通知通过，排期退修，唯一不符的是该教室字段。 |
| 原人修订 | 老灶头只把该字段改为木棉室。通知两行与首轮字节一致，WS-13 及排期变更说明保留。 |
| 复验 | 同一复核者用原检查再次核对，通过。交付[排期](../examples/workshop/expected/schedule.json)与通知均指向周日 14:30 的木棉室。 |

从源码根目录运行 `python tests/check_workshop.py`。其中「仅排期字段仍用旧教室」对应首轮，「正确稿保留历史旧值」对应修订后。随包脚本可复核判断条件，真实交接由本次独立执行产生，脚本本身不启动子代理。

## 本地识别范围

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

请求内容见[首页的两段示例](../README.md#一分钟试用)。执笔者和一位未执笔的复核者在不同的原生执行上下文工作。首轮交稿后，第二轮没有再点名技能。活动记录里，复核者的任务标识在初审、退修与复验时一致。下面只引用复核者（刁食客）的两段实际回报。英文首页提供译文，图鉴中的台词仅作示意。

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

前两条应返回 0。第三条有意核对错稿，应返回 1，并同时指出通知第 2 行和排期中 WS-28 的现行字段。无参数自测时，错误样例能被准确拒收也算 `PASS`。

| 交给检查器的内容 | 预期判断 |
| --- | --- |
| 两份现行信息都正确，排期历史还写着白桦室 | 通过，历史交代了旧教室和新教室 |
| 只在通知里沿用白桦室，或给第二行追加一句 | 拒收 `notices.txt#WS-28` |
| 通知正确，排期能解析却仍把 WS-28 排在白桦室 | 拒收 `schedule.json#current.WS-28` |
| 把 WS-13 的时间改成 11:00 | 拒收 `schedule.json#current.WS-13` |
| 两份原稿都留着旧教室 | 分别报告通知和排期的问题 |

这组用例展示了[项目内学习](../skills/baishi-inn/references/project.md#项目内学习)的一条边界。后续项目若允许改写通知，逐字比对就要重新评估。检查器能核对指定格式的文件，无法证明模型在新会话里找到了旧记录或修改了任何记忆。

要观察模型本身，可把 `TASK.md`、`source.json` 和 `draft/` 按相同相对路径复制进空项目，读取技能后只交任务原文。回到本源码目录，将实际结果目录作为参数交给检查器。不要把对照稿提供给受测者。任务完成且验过之后再比对输出与历史。模型表述可能变化，是否正确取决于产物。

## 检查发行物

**0.1.0** 使用 `dist/v0.1.0/` 作为构建输出目录。核对本轮文件时，请从该目录取两份 ZIP 和同一批的校验清单。若本机还留有同名旧包，请按目录和校验值区分。分发的源码 ZIP 不含 `dist/`。

### 配图规格

| 用途 | 源码相对路径 | 像素尺寸 | 要求 |
| --- | --- | --- | --- |
| [首页横幅](banner.png) | `docs/banner.png` | 2400 × 700 | 中英文首页共用 |
| [十二人合照](crew/overview.png) | `docs/crew/overview.png` | 1600 × 900 | 首页点击合照进入[图鉴](crew.md) |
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

第一条检查清单内文本的 UTF-8 编码和 LF 换行、内部相对链接与标题锚点、许可一致性和工坊用例。它还核对双语首页是否指向对应的客户端指南、两包的名称是否与构建版本相符。脚本按已核准的 SHA-256 检查两套演示图，并核对各语言的动图和静态入口。另核对图鉴的岗位顺序、配图路径、PNG 尺寸和数据块校验值。人物动作、场景和职责是否相符，需要对照图鉴逐一看图。

第二条按清单打包，回读归档并逐件比对文件。若目标目录中已有同名且内容不同的文件，工具会停止写入。请核准要保留的版本，再将旧件另存后重试。

| 文件 | 用途 |
| --- | --- |
| `baishi-inn-0.1.0-skill.zip` | [安装](../README.md#安装)时取出 `baishi-inn/`，内容应与源码的 `skills/baishi-inn/` 一致 |
| `baishi-inn-0.1.0-source.zip` | 解压后从 `baishi-inn-0.1.0/` 复跑，含技能、双语客户端指南、图鉴、示例和检查工具 |
| `SHA256SUMS.txt` | 核对同一批构建的两份 ZIP，避免混用同名旧件 |

在三件所在目录，可用 PowerShell 的 `Get-FileHash -Algorithm SHA256 -Path *.zip` 对照校验清单，或用 Linux 的 `sha256sum -c SHA256SUMS.txt`。校验和用于比对内容，无法证明发布者身份。

GitHub 自动生成的 [Source code 快照](https://docs.github.com/en/repositories/working-with-files/using-files/downloading-source-code-archives)不在校验清单内。重建比对限同一工具环境，其他压缩库版本可能产生不同的 ZIP 字节。

打包脚本只在本地检查和生成文件。各客户端的验证层级见[客户端指南](clients.md)。GitHub 线上发布、分享卡实际展示与商店分发未测。
