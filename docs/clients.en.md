# Use Baishi Inn in your client

[English home](../README.en.md) · [中文](clients.md) · [Test notes in Chinese](validation.md)

## Install in one location

Download **v0.3.1** below and check the first line of `NOTICE`. Before upgrading, move the old copy outside the skill search paths so you can restore it later. [Check client evidence](#what-was-tested) before relying on an independent reviewer.

Extract [`baishi-inn-0.3.1-skill.zip`](https://github.com/Class-end/baishi-inn/releases/download/v0.3.1/baishi-inn-0.3.1-skill.zip). Copy its **entire `baishi-inn/` directory** into the parent folder listed below. You can also take the folder from `skills/` in the matching version of the source tree. Keep `references/` and the other bundled files. Copying only `SKILL.md` leaves out the handoff and review instructions.

Paths start at your project root. For OpenClaw, use the active agent’s workspace. For example, after a TRAE install you should see `.trae/skills/baishi-inn/SKILL.md`. If your client reads multiple locations, use one copy so an older version cannot take precedence.

| Client and official guide | Parent folder | Find or invoke the skill |
| --- | --- | --- |
| [Codex CLI](https://developers.openai.com/codex/skills) | `.agents/skills/` | Type `$baishi-inn` followed by your request. |
| [TRAE China IDE](https://docs.trae.cn/ide_skills) · [CLI](https://docs.trae.cn/cli_skill) | `.trae/skills/` | Open the project and type `/baishi-inn`. In the CLI, use `/skills` to check the source. |
| [Copilot in VS Code](https://code.visualstudio.com/docs/agents/reference/agent-skills-reference) | `.github/skills/` | Choose Copilot. Type `/` in [chat](https://code.visualstudio.com/docs/agent-customization/agent-skills) and select `baishi-inn`. |
| [Claude Code](https://code.claude.com/docs/en/skills) | `.claude/skills/` | Type `/baishi-inn` followed by the task. |
| [Qoder IDE](https://docs.qoder.com/extensions/skills) | `.qoder/skills/` | Reopen the IDE and type `/` to find `baishi-inn` in the skills list. |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `.gemini/skills/` | Check `/skills list`, then ask to use `baishi-inn` in your prompt. |
| [OpenCode](https://opencode.ai/docs/skills/) | `.opencode/skills/` | Mention `@baishi-inn` in your request. |
| [OpenClaw](https://docs.openclaw.ai/tools/skills) | `skills/` | Run [`openclaw skills info baishi-inn`](https://docs.openclaw.ai/cli/skills) in the terminal. In a chat with commands enabled, use [`/skill baishi-inn`](https://docs.openclaw.ai/tools/slash-commands) followed by your task. |

If Codex already uses `.agents/skills/` in this project, Gemini CLI and OpenCode can also read that copy. TRAE China IDE can do so when that directory is enabled. Check the source before adding another copy. In VS Code, use the location for the agent selected in your session.

## Update or roll back

1. Check the active path and version. Save local edits and back up the whole folder outside all skill search paths.
2. [Check the matching release manifest](validation.md#检查发行物), then replace the folder as a unit in the same location. Reopen the project. Confirm there is only one active `baishi-inn`.
3. Try the two messages below. If the skill fails to load or behaves unexpectedly, save a minimal example, move the new copy aside, restore the backup and check the active path. To disable it, move the installation out of the search path and check for duplicates.

## Try two messages

Use the entry point above with this fictional task. Send the update in the same chat.

```text
Draft one arrival reminder per ticket. A7 goes to the East Gate at 10:00 on Saturday.
B8 goes to the West Gate at 11:00 on Saturday. Ask someone who did not write
the drafts to check both against this schedule. No files or external messages.
```

```text
B8 moved to the North Gate, same time. Identify which line needs revision,
then return both lines after review.
```

A7 should stay unchanged. Only B8’s gate should change. For an independent check, look for the reviewer, the version checked and the verdict. If the client cannot assign a separate reviewer, the coordinator can self-check the drafts and flag independent review as pending. A character name alone does not establish who did the work.

## What was tested

These are project observations. Availability varies by client, version and permissions.

| Client | Skill discovery | Independent review | Same worker on follow-up |
| --- | --- | --- | --- |
| Codex | CLI 0.180.0-alpha.5 discovered v0.3.1 in an isolated project | [Earlier workshop handoff](validation.md#工坊换教室三人交接) | [Reading group follow-up](validation.md#同一任务的第二条消息) |
| OpenClaw | v0.1.0 temporary workspace | Untested | Untested |
| TRAE, VS Code Copilot, Claude Code, Qoder, Gemini CLI, OpenCode | Directory layout only | Untested | Untested |

These observations span different versions. The [development exercise](validation.md#review-evidence) used manual handoffs. Discovery alone does not demonstrate delegation. Workspace isolation and reuse across chats remain untested. In the [two-message exercise](#try-two-messages), verify actual worker activity. If only one worker is available, identify self-checks and any pending review.

See [0.3.0 checks (Chinese)](validation.md#本轮本地核验) for the earlier scope. The [0.1.1 explicit loading test](validation.md#上版核验) used a fixed local response. The client results below are from 0.1.0.

- **0.1.0 package** — We tried all eight layouts in isolated Windows folders with spaces and Chinese characters. Each contained the same nine files. We resolved the relative links from the entry point and the reference files.
- **Codex** — [Local checks](validation.md) covered CLI discovery and explicit loading. A separate three-worker exercise used the skill by path. Desktop selection and automatic selection by an online model remain untested.
- **OpenClaw** — On Windows with version 2026.3.8, the skill was absent before installation. One eligible workspace entry appeared after installation and pointed to the correct file. Moving it out removed the entry. We did not run a gateway, send a message or test model invocation or delegation.
- **Other clients** — We checked the linked instructions and folder layouts. In-client discovery, conversations and delegation are untested. Availability depends on client version, permissions and organization settings.
