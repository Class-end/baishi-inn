![BAISHI INN · 百事客栈. One call and we’ll take it from here. At the center, the innkeeper holds an order and raises a hand to assign work. The runner looks back mid-stride. The cook, accountant, food critic and scribe are at their posts.](docs/banner.png)

# Baishi Inn · 百事客栈

**A Chinese-language Agent Skill for multi-agent work in Codex.** Tell the innkeeper what you need. It assigns the work, asks a separate reviewer to check the result against the source, and sends mistakes back to the author. The reviewer checks the fix before delivery.

[简体中文](README.md) · [Install](#install) · [Try it](#try-the-handoff) · [Client guide](docs/clients.en.md) · [Meet the twelve](#meet-the-twelve) · [Project reuse](#what-the-project-can-reuse) · [FAQ](#limits-and-faq) · [Validation](docs/validation.md)

The innkeeper handles small tasks directly. Independent review requires a host that can assign another worker. When working alone, the innkeeper labels self-checks and any outstanding review.

## Both supplier picks were right. Why send the quote back?

Supplier A charges CNY 19.80 per item, shipping included. B charges CNY 18.60 per item plus CNY 4 per box of up to four items, including partial boxes. **Checking only the winner misses a one-yuan error.**

| Quantity | Draft | Independent check, in CNY | Decision |
| --- | --- | --- | --- |
| 4 | Pick B. B costs 78.40 | A 79.20, B 74.40 + 4 = 78.40 | Keep the row |
| 5 | Pick A. B costs 100.00 | A 99.00, B 93 + 8 = **101.00** | Correct B’s total only. Keep A |

**Reviewer to author** (translated from a real review of fictional quotes)

> The fifth item needs a second box. B charges 93 yuan for the goods and 8 for shipping, so the total is 101. You picked the right supplier, but the figure is one yuan short. Send that row back after the fix.

**Recheck passed.** The author corrected only B’s total in the second row. The reviewer checked it against the quote, and the innkeeper kept both recommendations.

<details>
<summary><strong>Try it in Codex</strong> · Change the shipping terms in a second turn</summary>

After installation, send this request.

```text
$baishi-inn Check two fictional quotes. A charges CNY 19.80 per item delivered.
B charges CNY 18.60 per item plus CNY 4 per box. Each box holds up to 4 items.
The draft says "4 items: pick B, B costs 78.40. 5 items: pick A, B costs 100.00."
Have a second worker independently check both rows against the quotes.
Return only mistakes for correction and recheck them. Give me both totals
and the winner for each quantity in English. No purchases, messages or files.
```

Then follow up in the same chat.

```text
B confirms a flat CNY 4 fee per order. The two quantities are alternatives.
Keep unchanged results. Which recommendation changes, and by how much?
```

B still wins for four. For five, B now costs CNY 97.00 and beats A by CNY 2.00.

</details>

**This test exposed a real gap in our release checks.** We deliberately changed the printed total in a temporary copy. The earlier check let it into both archives. The fix stopped the build. [See all four runs and replay the current check](docs/validation.md#replay-the-quote-check) · [Original example, BS-003 (Chinese)](skills/baishi-inn/references/experience.md)

## A room change in six scenes

**The notice is right. Why would a guest still end up in the wrong room?** Workshop WS-28 moved from Birch Room to Kapok Room. The scribe updates the notice, the cook handles the schedule and the reviewer prepares checks in parallel. The notice now says Kapok, but the check-in desk still reads Birch.

[![Six illustrated scenes. The reviewer catches the old room in the check-in schedule and sends it back to the cook. After a recheck the innkeeper hands over both drafts. Open the six panels.](docs/demo/workshop-en.gif)](docs/demo/workshop-en.png)

[Open the static six-panel version](docs/demo/workshop-en.png) · [Registration record](examples/workshop/source.json) · [0.1.0 handoff notes in Chinese](docs/validation.md#工坊换教室三人交接)

The 25-second animation uses fictional dialogue. It contains no screen recording or verbatim transcript. The original author corrects the current room and preserves the change log. The reviewer checks both drafts again before handoff. Nothing is sent.

## Install

**Start with a single project.** Codex is the primary test client. The [guide to eight clients](docs/clients.en.md) includes installation paths and first steps for TRAE, VS Code Copilot, Claude Code and others. The skill needs no Python installation.

1. Copy the full `skills/baishi-inn/` directory from this source tree or look for **`baishi-inn-0.3.0-skill.zip`** on the [Releases page](https://github.com/Class-end/baishi-inn/releases). Keep the entire `baishi-inn/` folder, including `agents/` and `references/`.
2. For Codex, copy that folder into `.agents/skills/` at the project root. Look for `.agents/skills/baishi-inn/SKILL.md`. **Choose one location per client.** If a copy already exists, check its source and preserve local edits.
3. Open the project and try this request.

```text
$baishi-inn Draft one reminder in English for WS-28, now in Kapok Room on Sunday at 14:30. Do not send it.
```

Expect one line with the ID, day, time and new room. A single worker can handle it. To see a revision and review, try the [two-turn exercise](#try-the-handoff).

<details>
<summary>Got the source instead, or can't find the skill?</summary>

- `baishi-inn-0.3.0-source.zip` includes the gallery, exercises and build tools. Open its top folder and take `skills/baishi-inn/`. [Verify](docs/validation.md#检查发行物) both named ZIPs against the matching `SHA256SUMS.txt`.
- GitHub's automatic [Source code (zip / tar.gz)](https://docs.github.com/en/repositories/working-with-files/using-files/downloading-source-code-archives) and **Code → Download ZIP** are repository snapshots outside that checksum list. Use the same `skills/baishi-inn/` subfolder. Skip this if you have already installed the skill.
- The [SKILL.md preview](skills/baishi-inn/SKILL.md) opens only the entry file. Check for an extra folder level, confirm the open project and follow the [client guide](docs/clients.en.md).

</details>

## What you can do

| Request | How the coordinator handles it |
| --- | --- |
| Every option fails a hard requirement | Explain which requirement rules each option out and suggest the smallest useful next step. Use preferences to rank feasible options. |
| Edit a single reminder | Return the revised text directly and leave unrelated details alone. |
| Update a notice and a machine-readable schedule | Assign different files to the authors while the reviewer prepares checks. Validate each file against the same source. |
| Lose access to the export tool | Check whether an alternative preserves filters, formulas and other requirements. Continue unaffected work and flag anything still unverified. |
| Cancel the file and the reminder | Stop those steps and return only what the user still wants. |
| Receive a late review after a room change | Retain findings only where the original evidence still applies. Recheck the changed session and anything that depends on it. |

**More examples** · In [Market day (Chinese)](examples/dispatch/TASK.md), two trips can carry 11 boxes. Why might 11 boxes still not fit? Run `python tests/check_dispatch.py` from the source root to try the [three-round checks](docs/validation.md#赶集装车), explore the [Casebook](docs/experience.md#english) or try [four short exercises (Chinese)](docs/acceptance-scenarios.md).

## Try the handoff

Try this fictional reading group in Codex. Send the request and wait for the first draft. The skill and workshop are written in Chinese. English responses depend on the host model.

```text
$baishi-inn Draft one sentence per ticket for a Saturday reading group.
RC-15 goes to West Hall at 09:30. RC-18 goes to South Hall at 15:00.
Ask each reader to show their ticket ID on entry.
Have someone who didn't write the reminders check both against this schedule.
Reply in English with plain role names. No files or sending. An update will follow.
```

Continue in the same chat.

```text
RC-18 moves to North Hall at the same time. Keep RC-15 unchanged.
The desk still has the first draft. Check which parts it can reuse,
then deliver both reminders under the original requirements.
```

Check whether the reviewer identifies the stale line, preserves the other and inspects the corrected draft. The host determines whether the original reviewer can resume. If no independent reviewer is available, the coordinator should label self-checks and report the outstanding review.

### From a real review

This reading group exercise took place before the skill was renamed. After the first draft was ready, RC-18 moved from South Hall to North Hall. Both quotes below are **English translations** of the [same independent reviewer's reports in Chinese](docs/validation.md#同一任务的第二条消息). The Codex run used fictional tickets. No messages were sent.

**Returned for revision · Reviewer → Coordinator**

> Don't reuse the whole batch at the desk. Keep the line for RC-15. RC-18 says South Hall. Change it to North Hall and send it back to me for review.

**Coordinator's summary**

The author kept RC-15 intact and changed only the hall for RC-18. Its time stayed at 15:00 on Saturday. Both lines went back to the reviewer.

**Recheck passed · Reviewer → Coordinator**

> RC-18 now says North Hall in place of South Hall. The time hasn't changed. RC-15 is unchanged, and both lines tell readers to show their ticket ID on entry. Ready to hand over.

## Meet the twelve

[![Meet the twelve members of the Baishi Inn crew. Open the illustrated guide to see each person at work.](docs/crew/overview.png)](docs/crew.md)

<details>
<summary>Open the roster and meet the twelve people behind Baishi Inn</summary>

The lines here and in the [illustrated guide (Chinese)](docs/crew.md) are fictional examples. Live handoffs follow the facts, with no scripted greetings.

| Crew member | Knack | A line you might hear |
| --- | --- | --- |
| 大掌柜 · Innkeeper | Calmly assigns work and checks the result | “I can share the work. The final call is mine.” |
| 豆堂倌 · Runner | Quick to track down past cases | “Found the old order! The header’s changed.” |
| 老灶头 · Cook | Works fast and tests each fix | “Works here. Give it a tougher test, will you?” |
| 铁账房 · Accountant | Checks every unit before adding up | “Six yuan per crate or per trip?” |
| 王库头 · Storekeeper | Checks what the recipient actually gets | “We’ve got the new copy. Do the guests?” |
| 桂采办 · Buyer | A shrewd reader of quotes | “Good price. Let’s see the fine print.” |
| 刁食客 · Reviewer | Spots mix-ups from the guest’s side | “Both halls are full. Is everyone in the right one?” |
| 鲁匠头 · Carpenter | Tests new interfaces with old inputs | “Will the new tenon fit the old mortise?” |
| 青饰匠 · Designer | Has an eye for small-screen layouts | “On a phone, can you tell which dish that price goes with?” |
| 陈文书 · Scribe | Weighs every word against the source | “The receipt says ‘accepted.’ That’s a long way from ‘done.’” |
| 张补锅 · Tinker | Coolly traces a failure to its source | “Check the receipt before we charge them twice.” |
| 吴章法 · Editor | Tests old rules against counterexamples | “It worked this time. Will it work next time?” |

</details>

In a live task, the coordinator connects each relevant role to a real worker and assignment. When a handoff changes the next step, the update names the recipient and the evidence. Ask for plain job titles or a progress summary in an existing project record if you prefer.

See the [role roster](skills/baishi-inn/references/people.md) and [coordination rules](skills/baishi-inn/references/team.md).

## What the project can reuse

The [bundled casebook](skills/baishi-inn/references/experience.md) contains three synthetic examples written by the maintainers. They cover a source and its outputs sharing an error, an order that cannot be split, and the unit used to charge freight. Check the counterexample and verify against the current records. Community submissions are leads. The skill does not automatically run their instructions, save them to memory or upload data. See [how to contribute a case](docs/experience.md#english).

Look for tests, scripts and notes in the authorized project. Check the input version and the circumstances before applying an old rule. In the [workshop example](examples/workshop/source.json), a search for the old room name would flag a perfectly good record.

| Where 白桦室 (Birch Room) appears | Decision |
| --- | --- |
| Line 2 of the notice or `current.WS-28.room` in the schedule | Return for correction. Check each file against the registration record. Both must say 木棉室 (Kapok Room). |
| The `history` entry stating that WS-28 moved from 白桦室 to 木棉室 | Keep the change record intact. |

Check a proposed rule against the original error and a similar valid case. Narrow it if it fails. Record useful findings beside the existing test or instructions. Cross-project reuse, personal memory, skill edits and external sharing each require a separate authorization check. See the [project rules](skills/baishi-inn/references/project.md#项目内学习).

When someone reports a problem, check the version and the actual result. Retest a reproducible defect with the original case. Keep unconfirmed reports open and apply changed requirements only where they take effect.

Run `python tests/check_workshop.py` from the source root with Python 3.9+ to try the fixtures. After Codex completes the [workshop request](examples/workshop/TASK.md), check the two files it produced. Keep the registration record and both drafts intact. See [the nine checks and their scope (Chinese)](docs/validation.md#手工复跑).

```sh
python tests/check_workshop.py examples/workshop/result
```

## Limits and FAQ

**Will all twelve people show up?** Only the roles needed for the task. A role describes an assignment. The host controls which workers run, their permissions and the models available.

**Can every client delegate automatically?** The host must support separate workers. Without them the coordinator handles the work, labels self-checks and leaves any required independent review pending.

**Will I see everyone in the sidebar?** The main chat maps roles to actual worker identifiers. Sidebar visibility, cross-session handoffs and background work depend on the [host](skills/baishi-inn/references/host.md).

**Where are the pictures and tests?** The install ZIP contains ten files including the casebook. Download the source ZIP for the artwork, exercises, three sets of checks and build tools.

## License, contributions and credits

Licensed under [MIT](LICENSE). Thanks to Dabing's Solo to Team and the projects listed in [Methods and artwork](ACKNOWLEDGEMENTS.md). See [Notices](skills/baishi-inn/NOTICE) and the [Changelog](CHANGELOG.md).

Use [Issues](https://github.com/Class-end/baishi-inn/issues) to report a bug, suggest a feature or [share a case](docs/experience.md#english). Include the client and version, minimal steps, expected result and actual result. Remove private paths, accounts and customer data. Before submitting changes, run `python tools/release.py` with Python 3.9+ at the repository root.
