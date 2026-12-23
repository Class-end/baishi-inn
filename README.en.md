![BAISHI INN · 百事客栈. One call and we’ll take it from here. At the center, the innkeeper holds an order and raises a hand to assign work. The runner looks back mid-stride. The cook, accountant, food critic and scribe are at their posts.](docs/banner.png)

# Baishi Inn · 百事客栈

[![Check Baishi Inn](https://github.com/Class-end/baishi-inn/actions/workflows/check.yml/badge.svg?branch=main)](https://github.com/Class-end/baishi-inn/actions/workflows/check.yml)　[简体中文](README.md) · [MIT](LICENSE) · [Changelog](CHANGELOG.md)

**A Chinese-language multi-agent skill for Codex.** Describe the outcome and constraints. The innkeeper handles small tasks directly. When the client can assign another worker, a reviewer checks the draft against the brief and verifies corrections. A solo worker identifies self-checks and any outstanding independent review.

**[Download v0.3.1](https://github.com/Class-end/baishi-inn/releases/download/v0.3.1/baishi-inn-0.3.1-skill.zip)**　[Try it](#try-the-handoff) · [Examples](examples/README.en.md) · [Meet the twelve](#meet-the-twelve) · [Eight clients](docs/clients.en.md)

## Install

Check that the first line of [NOTICE](skills/baishi-inn/NOTICE) says **0.3.1**. When upgrading, move the previous version outside the skills directory and keep one copy per project.

1. Extract the ZIP. Put the whole `baishi-inn/` folder in `.agents/skills/` in your Codex project. No Python needed.
2. Check for `.agents/skills/baishi-inn/SKILL.md`. Open that project in Codex and select `$baishi-inn` in chat.

[Install, update and troubleshoot](docs/clients.en.md) · [Verify downloads](docs/validation.md#检查发行物) · [Read the skill](skills/baishi-inn/SKILL.md)

## Try the handoff

Paste this into Codex. Can the reviewer find a pricing error when both supplier picks are correct?

```text
$baishi-inn Check this quote.
Fictional. No orders or messages.
A costs CNY 19.80 each delivered.
B costs CNY 18.60 each plus CNY 4
per box of up to four items.
Count partial boxes as full.
Draft for 4: pick B. B is 78.40.
Draft for 5: pick A. B is 100.00.
Have a separate reviewer check
the math and return any errors.
Verify the fix. Give both totals
and the winner for each row.
```

## Both supplier picks were right. Why send the quote back?

**Item five needs a second box.** B charges CNY 93 for the goods and 8 for shipping. A check of the winner alone misses a one-yuan error.

| Items | A (CNY) | B (CNY) | Pick |
| --- | ---: | ---: | --- |
| 4 | 79.20 | 78.40 | B |
| 5 | 99.00 | **101.00** | A |

**Reviewer to author** (translated from the maintainers’ notes on [this fictional quote](docs/validation.md#replay-the-quote-check))

> The fifth item needs a second box. B charges 93 yuan for the goods and 8 for shipping, so the total is 101. You picked the right supplier, but the figure is one yuan short. Send that row back after the fix.

**Recheck passed.** The author corrected only B’s total in the second row. The reviewer checked it against the quote, and the innkeeper kept both recommendations.

Now ask **“B charges CNY 4 once per order. Treat the quantities as alternatives. Which row changes?”** For five items B now costs 97, beating A by 2. The four-item row stays the same.

[Try both turns](examples/README.en.md#supplier-quotes) · [Reproduce two errors in Python](examples/quote/README.md#english) · [Check the original example](docs/validation.md#replay-the-quote-check) · [Review evidence and limits](docs/validation.md#review-evidence)

## How work changes hands

[![The innkeeper assigns work, the developer builds it, a reviewer checks it and sends errors back, and the delivery lead checks the files.](docs/handoff.png)](docs/handoff.png)

This diagram shows a coding handoff. The reviewer can prepare cases from the brief while the developer writes code. Tests run once a build is ready. The original author fixes errors. The innkeeper checks the final files and review results.

**Independent review requires a separate worker.** If only one worker is available, the skill labels self-checks and calls out any outstanding independent review. [Client capabilities (Chinese)](skills/baishi-inn/references/host.md)

<details>
<summary><strong>A room change in 25 seconds</strong> · Why did students go to the wrong room after the notice was fixed?</summary>

[![Six illustrated scenes. The reviewer catches the old room in the check-in schedule and sends it back to the cook. After a recheck the innkeeper hands over both drafts. Open the six panels.](docs/demo/workshop-en.gif)](docs/demo/workshop-en.png)

[Open the static panels](docs/demo/workshop-en.png) · [Registration record](examples/workshop/source.json) · [Handoff notes in Chinese](docs/validation.md#工坊换教室三人交接)

The animation uses fictional dialogue to show separate checks of a notice and a schedule. No client was recorded and no notices were sent.

</details>

## Choose a task

- **Edit one ticket.** [Reading group](examples/README.en.md#reading-group) shows how to keep the other message intact.
- **Build a tool.** [Supplier quotes](examples/quote/README.md#english) has 68 checks. How many pass on each deliberately broken copy?
- **Check feasibility.** [Market day](examples/dispatch/TASK.md) has capacity for 11 boxes. Why might 11 boxes still fail to fit?
- **Challenge the coordinator.** [Four exercises in Chinese](docs/acceptance-scenarios.md) cover swapped records, cancelled work, conflicting sources and past advice.

## Meet the twelve

[![Open the illustrated guide to the twelve roles](docs/crew/overview.png)](docs/crew.md)

The [illustrated guide](docs/crew.md) explains each job. The task and client determine how many workers actually participate.

## What the project can reuse

A previous quote charged per box. Check the current terms before reusing that rule. Save supporting evidence, exceptions and checks with the project. The [casebook](docs/experience.md#english) includes three synthetic examples. Community submissions need review. The skill never automatically uploads project records.

## Limits and FAQ

**Missing skill?** Check your project, directory nesting and duplicate installs in the [client guide](docs/clients.en.md). Discovery and multi-agent execution need separate checks.

**Where are the examples?** [`baishi-inn-0.3.1-source.zip`](https://github.com/Class-end/baishi-inn/releases/download/v0.3.1/baishi-inn-0.3.1-source.zip) includes the exercises, quote program and checks. The skill ZIP contains only the runtime files.

## Contribute

[Contribution guide](CONTRIBUTING.md#english) · [Roadmap](ROADMAP.md#english) · [Validation](docs/validation.md) · [MIT](LICENSE)

Thanks to Dabing’s 一人成队 and other projects. See [credits](ACKNOWLEDGEMENTS.md) and the [bundled notice](skills/baishi-inn/NOTICE).
