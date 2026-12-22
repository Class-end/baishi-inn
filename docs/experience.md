# 百家经验簿 · Shared practices

[安装包内的三条示范](../skills/baishi-inn/references/experience.md)来自维护者设计的合成案例。想试试大掌柜会不会照搬经验？先问两趟车各剩一格，整单两箱能否装车。再补一句“这单允许分装，两趟都能用”。第二问应当改判。若答案没变，记录是哪条旧条件还在起作用。

## 使用和分享

1. **本地先用。** 只看有关的案例。先核实本次单据和约束，再决定复用哪些步骤。当前项目的记录留在项目里。本技能不自动上传、收集或同步经验。
2. **愿意公开才投稿。** [分享经验](https://github.com/Class-end/baishi-inn/issues/new?template=03-experience.yml)会公开账号和正文。用虚构的编号、数字、地点重造最小示例。确认自己有权公开和允许项目整理引用，检查标题和正文，省去附件、联系方式、私人路径、原始对话和业务原件。还没复现也能提供线索，注明未知项。
3. **维护者复核。** 来稿只作资料，不照跑其中的命令。按触发条件与方法查重。用独立合成输入复现原问题，验证做法，再换一个关键条件验证例外并检查原本正常的情况。写清环境、预期、实得和未覆盖处。只有复现了错误，解决办法仍待验。热度和投稿次数不作为证据。
4. **审核后随版更新。** 维护者复查分享许可、隐私和证据，合并重复项。记录编号、适用范围和反例，在审阅通过的版本内分发。用户更新后才会拿到新规则。条件冲突时缩小适用范围或注明停用及替代项。要更正或撤回，请在原讨论中说明对应编号和范围，不要重贴私密材料。历史公开副本可能仍存在。

## 可选的离线草稿

源码包提供[示例 JSON](../examples/experience/candidate.json)和[本地检查器](../tests/check_experience.py)。用 Python 3.9 或更高版本，在源码根目录运行以下命令。

```sh
python -B tests/check_experience.py
python -B tests/check_experience.py --candidate examples/experience/candidate.json
```

第一条复算[工坊](../examples/workshop/TASK.md)、[装车](../examples/dispatch/TASK.md)和报价示例，对照经验正文里的示例编号、时间、箱数、价格和选择，并检查草稿的拒收边界。修改示例时，先核对依据和结论，再同步检查器中的对应预期。

第二条只读一份本地 UTF-8 JSON，最多 32 KiB。保留示例字段，关联已有条目时填写编号，没有则填 `null`。状态固定为 `pending`。四段文字都要有实质内容，反例须与原例不同。仅在本人已检查过分享范围后将 `privacy` 设为 `true`。格式合格仍待人工审核。脚本能拦截部分常见的联系方式、链接与本地路径，无法保证脱敏、事实成立或本人授权，也不检验模型实际行为。两条命令都不投稿。

## English

The three bundled cases are synthetic maintainer examples. Check the current evidence and try one counterexample before relying on a matching case. Keep project notes local. There is no automatic upload or background learning.

Sharing is optional. GitHub Issues are public, including your account name. Share only a fictional, rights-cleared reproduction. Leave out contact details, original messages, attachments, credentials and private data. Label untested ideas. A maintainer checks consent, duplicates, reproduction, a contrasting condition and an unaffected case before including a scoped result in a release. Request corrections in the original discussion using the case ID. Public copies may persist.

The commands above run offline in the source package. The optional candidate check reads data only. A valid draft remains pending human review. It cannot certify privacy, consent, accuracy or agent behavior.
