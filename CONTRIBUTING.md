# 一起把百事客栈做得更好

[首页](README.md) · [English](#english) · [路线图](ROADMAP.md)

**写一条能让别人复现的差异。** 例如，买五个时推荐正确，乙的总价却少算一元。附原条件、具体输出和预期金额就够了。

| 你遇到的情况 | 从这里开始 |
| --- | --- |
| 交件有错、安装失败 | [报告问题](https://github.com/Class-end/baishi-inn/issues/new?template=01-problem.yml)，说明版本、客户端、最短步骤、预期和实际结果。 |
| 有更省事的做法 | [建议功能](https://github.com/Class-end/baishi-inn/issues/new?template=02-improvement.yml)，给一个旧办法失效的例子和成功标准。 |
| 有能复用的经验 | [分享经验](https://github.com/Class-end/baishi-inn/issues/new?template=03-experience.yml)，带上适用条件和一个反例。先读[收录规则](docs/experience.md)。 |

Issue、附件和提交记录都可能公开。用合成数据替代真实业务、姓名、联系方式、设备信息、私有路径和聊天记录。检查截图边角与文件元数据。不要贴凭据、令牌或私有日志。

## 提交改动

1. 从当前主分支另开分支。一次解决一个问题，说明会影响哪些产物。首页变化请同步中英文，示意图提供可读文字。
2. 先给出一个能复现问题的例子，再给一个原来就正确的对照。若新增随源码分发的文件，在 [tools/release.py](tools/release.py) 中更新对应清单。
3. 用 Python 3.9+ 在仓库根运行 `python -B -X utf8 tools/release.py`。涉及报价演示时，再跑 `python -B examples/quote/replay.py`。打包与校验见[验证手册](docs/validation.md#检查发行物)。
4. 提交 Pull Request，说明前后差异、实际检查及未测范围。不要附本地构建目录。新增材料需确认可公开，保留适用的来源和许可。

自动检查能核对文件、示例和一部分格式。涉及客户端行为的改动，还请写明实际看到了什么。社区经验经复现和审核后才考虑收录。

## English

Use the forms for [bugs](https://github.com/Class-end/baishi-inn/issues/new?template=01-problem.yml), [suggestions](https://github.com/Class-end/baishi-inn/issues/new?template=02-improvement.yml) or [case submissions](https://github.com/Class-end/baishi-inn/issues/new?template=03-experience.yml). Include a minimal fictional example, the expected outcome and the observed difference. Remove private details from text, images, metadata and logs.

Open a focused pull request from a branch based on main. Keep both homepages in sync. Test the failure and a valid case with Python 3.9+ using `python -B -X utf8 tools/release.py`. For quote changes also run `python -B examples/quote/replay.py`. Describe manual observations, untested behavior and relevant attribution. See [case review](docs/experience.md#english).
