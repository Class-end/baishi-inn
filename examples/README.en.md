# Pick an exercise

[Home](../README.en.md) · [简体中文](README.md) · [Install](../README.en.md#install) · [Validation](../docs/validation.md)

Try [supplier quotes](#supplier-quotes) or the [reading group](#reading-group) in chat. Use the [Python tool](quote/README.md#english) to replay two errors locally. All inputs are fictional.

## Supplier quotes

Check both totals and recommendations. Change one term and see whether the reviewer recalculates the affected row.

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

[Review evidence](../docs/validation.md#replay-the-quote-check) · [Try two broken copies](quote/README.md#english)

## Reading group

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

The excerpts below come from the maintainers’ notes. The original conversation is private. See [review evidence and limits](../docs/validation.md#review-evidence).

This reading group exercise took place before the skill was renamed. After the first draft was ready, RC-18 moved from South Hall to North Hall. Both quotes below are **English translations** of the [same independent reviewer's reports in Chinese](../docs/validation.md#同一任务的第二条消息). The Codex run used fictional tickets. No messages were sent.

**Returned for revision · Reviewer → Coordinator**

> Don't reuse the whole batch at the desk. Keep the line for RC-15. RC-18 says South Hall. Change it to North Hall and send it back to me for review.

**Coordinator's summary**

The author kept RC-15 intact and changed only the hall for RC-18. Its time stayed at 15:00 on Saturday. Both lines went back to the reviewer.

**Recheck passed · Reviewer → Coordinator**

> RC-18 now says North Hall in place of South Hall. The time hasn't changed. RC-15 is unchanged, and both lines tell readers to show their ticket ID on entry. Ready to hand over.

## Files and programs

Use Python 3.9+ at the root of the v0.3.1 source tree.

- [Quote tool](quote/README.md#english) · `python examples/quote/replay.py` checks whether a wrong price slips past a correct recommendation.
- [Workshop](workshop/TASK.md) · [Check both files](../docs/validation.md#手工复跑). The attendee notice and the schedule used by the program must agree with registration.
- [Market day](dispatch/TASK.md) · `python tests/check_dispatch.py` checks individual assignments and indivisible orders.
- [Casebook](../docs/experience.md#english) · `python tests/check_experience.py` checks arithmetic and the submission format. Inclusion still needs human review.

## Other tasks

| Request | How the coordinator handles it |
| --- | --- |
| Every option fails a hard requirement | Explain which requirement rules each option out and suggest the smallest useful next step. Use preferences to rank feasible options. |
| Edit a single reminder | Return the revised text directly and leave unrelated details alone. |
| Update a notice and a machine-readable schedule | Assign different files to the authors while the reviewer prepares checks. Validate each file against the same source. |
| Lose access to the export tool | Check whether an alternative preserves filters, formulas and other requirements. Continue unaffected work and flag anything still unverified. |
| Cancel the file and the reminder | Stop those steps and return only what the user still wants. |
| Receive a late review after a room change | Retain findings only where the original evidence still applies. Recheck the changed session and anything that depends on it. |

[Four short exercises](../docs/acceptance-scenarios.md) · [Illustrated guide](../docs/crew.md)
