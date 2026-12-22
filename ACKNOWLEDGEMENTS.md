# 致谢与方法来源

百事客栈（Baishi Inn）将以下工作方法用于中文协作场景。技能可以离线读取本地规则，不会自动安装或调用这些项目。此处列出方法来源，具体许可仍以各上游为准。安装包内保留了[相关版权与许可声明](skills/baishi-inn/NOTICE)。

## 交件与接手

感谢大冰（Dabing）的[一人成队 · Solo to Team](https://github.com/dabingfy-dot/solo-to-team-skills)。以下几处对本项目影响最大。

| 参考 | 在本项目中的用法 |
| --- | --- |
| [派发与接收](https://github.com/dabingfy-dot/solo-to-team-skills/blob/main/skills/dispatch-accept-verify/SKILL.md)和[交接案例](https://github.com/dabingfy-dot/solo-to-team-skills/blob/main/mas/evidence/handoff.md) | 把接单、提交、核收和接受分开，指向实际版本 |
| [交付证据](https://github.com/dabingfy-dot/solo-to-team-skills/blob/main/skills/evidence-before-done/SKILL.md) | 为完成判断找直接证据，按任务风险选检查 |
| [案例记录](https://github.com/dabingfy-dot/solo-to-team-skills/blob/main/skills/ops-case-notes/SKILL.md) | 在项目内保留可复用且适用范围明确的做法 |
| [操作说明](https://github.com/dabingfy-dot/solo-to-team-skills/blob/main/skills/beginner-ops-writing/SKILL.md) | 人工接手时写准入口、动作和可观察的结果 |

参见上游的 [MIT 许可](https://github.com/dabingfy-dot/solo-to-team-skills/blob/main/LICENSE)和[适用范围](https://github.com/dabingfy-dot/solo-to-team-skills/blob/main/NOTICE)。本包不包含上游头像、岗位包、私人素材或平台适配包。

## 执行与复核

- [Superpowers](https://github.com/obra/superpowers) 的并行分工、评审返工、验证与工作树实践。
- [Zypher](https://github.com/ZypherHQ/agent-orchestration-skill) 的上下文传递与回报，[Agent-Team](https://github.com/EthanHuangEbor/Agent-Team) 的方案核对与退回意见。
- [Spec Kit](https://github.com/github/spec-kit)、[GSD Core](https://github.com/open-gsd/gsd-core/tree/next) 和 [BMad Method](https://docs.bmad-method.org/learn/learn-and-adjust/) 的需求检查、阶段计划与变更处理。
- [Codex 技能指南](https://learn.chatgpt.com/docs/build-skills) 与[子代理文档](https://learn.chatgpt.com/docs/agent-configuration/subagents)提供宿主接口背景。[TRAE 宝的公开说明](https://docs.trae.cn/ide_personal-assistant?lang=zh)提供项目协调的设计参考。

## 经验与迭代

- [Anthropic skill-creator](https://github.com/anthropics/skills/tree/main/skills/skill-creator) 的行为评估思路，以及 [Compound Engineering](https://github.com/EveryInc/compound-engineering-plugin) 的经验归档方法。
- [SkillHone](https://arxiv.org/abs/2606.08671) 关于取舍依据的记录，[WikiSkill](https://arxiv.org/abs/2608.27454) 关于筛选经验的研究。本文档不把论文结果当成本项目的实测收益。

## 插画与素材

人物与工作场景依据[公开名册](skills/baishi-inn/references/people.md)原创设计。[首页横幅](docs/banner.png)和[分享预览图](docs/social-preview.png)画的是客栈派活的场面。木梁下悬着灯笼，柜台前后共六人。大掌柜居中持单，抬手派活。豆堂倌迈步回头听令，老灶头、铁账房、刁食客和陈文书各就各位。题字配以朱印。全员形象见[十二人合照](docs/crew/overview.png)。[客栈办事图](docs/handoff.png)选用本项目四幅岗位插画重新编排，箭头表示交件与退修顺序。

早期构图参考了台北故宫博物院藏[沈源《清明上河图》](https://digitalarchive.npm.gov.tw/Collection/Detail/5701?dep=P)和[《清院本清明上河图》](https://digitalarchive.npm.gov.tw/Collection/Detail/3782?dep=P)中人物、店铺与街巷的安排。未下载或挪用馆藏图像，也未使用第三方角色图、图库照片或上游头像。

人物与景物用代码勾线，配以数字水彩和纸纹，经 PyMuPDF、NumPy、OpenCV 和 Pillow 渲染、处理与合成。图片标题用本机字体排版并栅格化。项目不分发字体文件或绘图依赖。AI 辅助编写绘图代码和审阅。项目原创插画沿用 [MIT 许可](LICENSE)。

[中文](docs/demo/workshop-zh.png)和[英文](docs/demo/workshop-en.png)六格图及对应动画取材于本项目的[合成工坊案例](examples/workshop/TASK.md)，用原创角色和 Pillow 排版、逐帧合成。对白为情景创作，未录制真实客户端。可另查[本地工坊演练](docs/validation.md#工坊换教室三人交接)。

[图鉴](docs/crew.md)中的示意台词用于说明交接语气。[案例页](examples/README.md#读书会)的退修与复验原话摘自更名前[读书会演练的实际回报](docs/validation.md#同一任务的第二条消息)，[英文版](examples/README.en.md#reading-group)标明译文。首页引用[模拟采购表复核](docs/validation.md#一元错价复验)。
