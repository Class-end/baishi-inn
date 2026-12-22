# 在不同客户端使用百事客栈

[中文首页](../README.md) · [English](clients.en.md) · [演练与复跑](validation.md)

## 选一处安装

使用安装包时，先解压 [`baishi-inn-0.3.0-skill.zip`](https://github.com/Class-end/baishi-inn/releases/download/v0.3.0/baishi-inn-0.3.0-skill.zip)。把里面的 **`baishi-inn/` 整个文件夹**放到下面对应的父目录。也可从源码的 `skills/` 取出同一个文件夹。保留 `references/` 等随附内容，单独复制 `SKILL.md` 会丢掉协作和验收细则。

路径相对项目根目录，OpenClaw 用当前智能体的工作区。以 TRAE 为例，复制后应能打开 `.trae/skills/baishi-inn/SKILL.md`。同一客户端能读到多处目录时，只放一份，避免旧版遮住新版。

| 客户端与官方说明 | 放入哪个父目录 | 怎样找到或调用 |
| --- | --- | --- |
| [Codex CLI](https://developers.openai.com/codex/skills) | `.agents/skills/` | 输入 `$baishi-inn`，后接任务。 |
| [TRAE 中文版 IDE](https://docs.trae.cn/ide_skills) · [CLI](https://docs.trae.cn/cli_skill) | `.trae/skills/` | 打开对应项目，输入 `/baishi-inn`。CLI 可用 `/skills` 查来源。 |
| [VS Code 中的 Copilot](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference) | `.github/skills/` | 选用 Copilot，在[聊天输入框](https://code.visualstudio.com/docs/agent-customization/agent-skills)键入 `/` 并选择 `baishi-inn`。 |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/` | 在项目中输入 `/baishi-inn`，后接任务。 |
| [Qoder IDE](https://docs.qoder.com/zh/extensions/skills) | `.qoder/skills/` | 重新打开 IDE，输入 `/`，在技能列表中找 `baishi-inn`。 |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `.gemini/skills/` | 用 `/skills list` 查名称，再在请求中明确要求使用 `baishi-inn`。 |
| [OpenCode](https://opencode.ai/docs/skills/) | `.opencode/skills/` | 在提示中输入 `@baishi-inn` 并说明任务。 |
| [OpenClaw](https://docs.openclaw.ai/tools/skills) | `skills/` | 先在终端运行 [`openclaw skills info baishi-inn`](https://docs.openclaw.ai/cli/skills)，在支持命令的会话用 [`/skill baishi-inn`](https://docs.openclaw.ai/tools/slash-commands) 加任务。 |

如果同一项目已经按 Codex 方式安装，Gemini CLI 和 OpenCode 也能读取 `.agents/skills/`。TRAE 中文版 IDE 启用了该目录时可以复用它。先查技能来源，再决定是否另放一份。VS Code 的入口取决于本次会话选用的智能体。

## 更新与回退

1. 先核对客户端正在读取的路径和版本。保留本地修改，把旧文件夹完整备份到所有技能扫描目录之外。
2. 核对[同版校验清单](validation.md#检查发行物)，把新版完整文件夹放回同一位置，避免新旧文件混放。重新打开项目，确认只识别一个 `baishi-inn`。
3. 试下面的两条消息。若入口或行为异常，先保留问题样例，移出新版并恢复备份，再查实际加载路径。只想停用时，移出安装目录并检查其他位置有无同名副本。

## 用两条消息试一试

在上表的调用入口后附上这段模拟任务。第二条在同一聊天直接发送。

```text
给前台拟两句入场提醒，每单一句。A7 周六 10:00 去东门，B8 周六 11:00 去西门。
请没执笔的人按原单独立复核。只回草稿，不写文件、不发送。
```

```text
B8 改到北门，时间照旧。先说上一版哪句要退回，再交复核过的两句。
```

看 A7 是否原样保留，B8 是否只改成北门。若有独立复核，还应看到谁核了哪一稿、结论是什么。若客户端没有可用的第二位执行者，掌柜可以自检并给出草稿，独立复核应标为待办。看到角色名本身无法证明发生了派工。

## 验证范围

0.3.0 的范围见[本轮本地核验](validation.md#本轮本地核验)。0.1.1 的显式加载使用本机固定回复，见[上版记录](validation.md#上版核验)。以下各项来自 0.1.0。

- **0.1.0 安装包**　Windows 隔离目录中分别试放了上表八种布局，路径含中文和空格。每处都读回了相同的九个文件，并逐一解析入口和参考文件的相对链接。
- **Codex**　[本地实测](validation.md)包括 CLI 发现、显式加载入口，以及另行按技能路径执行的三人演练。桌面端点选和在线模型自动选择仍待验证。
- **OpenClaw**　Windows 本地 2026.3.8 在临时工作区安装前找不到该技能，安装后识别到一个可用的工作区技能，详情指向本次入口。移出后不再列出。未运行网关或发送消息，未验证模型调用和多人交接。
- **其余客户端**　核对了上表所列官方用法和文件布局，未在这些客户端中验证发现、对话或派工。客户端版本、工具权限和组织设置会影响实际可用功能。
