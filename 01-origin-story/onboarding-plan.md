# Investigation plan: what went wrong with 4.2

_Private working plan. Goal: list the candidate explanations for what happened after Release 4.2, with evidence for and against each, and what is still unknown. No deadline set (see open items)._

**Labels.** **[Fact]** = stated in a repo file. **[Source]** = someone's claim, not checked. **[Guess]** = mine, to be tested.

## What I know so far

- **[Fact]** 4.2 shipped on 12 Aug 2026. Per `CHANGELOG.md` and `config.py`: proximity weight 0.45 → 0.60, recent-acceptance weight 0.40 → 0.25, capability weight unchanged (0.15), offer timeout 90s → 60s. Console filter persistence also shipped, but it's not in the routing code.
- **[Fact]** In the code, a "no" and a missed offer both subtract 0.12 from a responder's recent-acceptance score. A "yes" adds 0.08. Nothing else changes the score. Anyone 45+ minutes away scores 0 on proximity.
- **[Source]** Since 4.2, fewer callouts are being taken and complaints are up (Priya's handoff, the Module 1 brief).
- **[Source]** Priya's read: mostly seasonal (August is always soft), plus the timeout cut. She also says she made calls "faster than I checked them."
- **[Fact]** The repo has no numbers, no tickets (`00-rook/feedback` is empty) and no usable code history, so I can't diff 4.1 against 4.2. "What changed" rests on the changelog and the "was X until 4.2" comments.

## Questions to answer, in order

| # | Question | Evidence needed | Ask (by role) |
|---|---|---|---|
| 1 | How far did offers taken fall, and when did it start? | Offers sent and taken by week, before and after 12 Aug | Engineering manager (rough), data analyst |
| 2 | What exactly does "acceptance rate" count? Does it separate a "no" from a missed offer? | Metric definition in the Glossary; database columns | Data analyst, engineering manager |
| 3 | Is the drop seasonal? | The same weeks in earlier years | Data analyst |
| 4 | What did the 90s → 60s timeout change? | Missed vs. declined offers and response times, before and after | Engineering manager, staff engineer |
| 5 | What did the weight change do? | Offers per responder before and after, and whether the shift follows distance or past acceptance | Staff engineer, data analyst |
| 6 | Did anything else change in 4.2? | Real commit history, release notes and their comments | Engineering manager, staff engineer |
| 7 | What are handlers and responders saying, and how many? | Ticket counts and the complaints in their own words | Support lead |
| 8 | What was 4.2 meant to achieve, and what is committed next? | Q3 roadmap, Releases page | Director of Product |

Do 1 and 2 first: the others depend on knowing how big the drop is and what is being counted.

## Candidate explanations to test

All **[Guess]** until the evidence is in.
- **Seasonal dip.** Priya's view. Needs Q3.
- **Timeout cut.** The change is a **[Fact]**; its effect is unknown. Needs Q4.
- **Weight shift.** The change is a **[Fact]**; its effect is unknown. Needs Q5.
- **Several at once.** Two changes shipped together over a seasonal pattern, so the repo alone can't separate them.

## Open items and risks

- **No deadline.** Without a checkpoint date this could drift. Decide one. Owner: me.
- **Roles, not names.** Map roles to people with the Team directory (wiki).
- **Wiki and database.** Not connected in the session that wrote this, so every number above is still missing.
- **Priya's read.** It's one person's view, written before she had checked it. Test it, don't build on it.
