# Dispatch research synthesis

Generated from the data block in `interview-synthesis.html`, which is the source of truth. Edit the data there, then regenerate this file.

Four handler interviews from September 2026, 155 support tickets filed by 12 handlers, and the ping records for all 16 responders, 29 June to 7 September 2026. The interviews and tickets are largely independent: only Mr. Ambrose appears in both. No responder was heard directly.

## Bottom line

- **What we believe:** missed pings jumped from 1–3% to 21.5% on release and are still 13%. Four responders who missed heavily that week have since been pushed out: from 11–14 pings a week to almost none, even in their own areas.
- **How sure we are:** sure of what happened: the ping data measures it. Not sure why. The data has no answer times or ranking scores, so the link to the 60-second wait and the scoring is inference.
- **What to do next:** ask engineering for answer times and the four's acceptance scores, and take this to the staff engineer. Don't read the recovering acceptance rate as a fix. Any change must not bring back July's far-away pings.

## How the story changed with each source

- **Interviews only:** a few handlers feel callouts vanish faster than they used to, and some responders seem quiet. No dates, no scale, nothing to rule out a soft August.
- **+ Support tickets:** two separate problems tied to the release. Lost callouts start on release day across 11 of 12 handlers. Quiet phones start five days later, from four handlers.
- **+ Ping data:** one chain, not two problems. Missed pings jumped for everyone, and the four who missed most in release week were then almost cut off, even in their own areas. Tickets named the wrong four: the hardest hit, Vesper and Meteor Mite, appear only in the interviews.

## Findings board

| ID | Finding | Interviews | Tickets | Ping data | Confidence | So what |
|---|---|---|---|---|---|---|
| | **Callouts: who gets pinged and whether they can answer** | | | | | |
| F1 | Responders lose callouts they were trying to answer. Missed pings went from 1–3% a week to 21.5% in release week and are still 13%. | 3 of 4 | 11 of 12 | 1 of 1 | High | The most widespread problem, and it hits every responder. The cut from 90 to 60 seconds is the obvious suspect. |
| F3 | Four responders have gone almost silent: Vesper, Farlight, The Undertow and Meteor Mite, from 11–14 pings a week to 0–1. | 2 of 4 | 4 of 12 | 1 of 1 | High | The most serious problem for the people affected, and it is getting worse, not better. Others pick up their work. |
| F15 | The quiet four are skipped even for callouts in their own areas, which have as much work as before. | – | – | 1 of 1 | High | This is the July complaint that 4.2 was meant to fix, back again for these four. |
| F16 | The headline acceptance rate is recovering, but partly because the four quiet responders are hardly asked any more. | – | – | 1 of 1 | High | Don't read the recovery as the problem going away. Report acceptance per responder, not only in aggregate. |
| F17 | Travel-time estimates are badly wrong for three responders, but that doesn't explain who went quiet. | – | – | 1 of 1 | High | A separate data problem worth fixing. Not the cause of F3. |
| F18 | Fewer callouts came in from mid-August: about 139 a week before, 110–127 after. | – | – | 1 of 1 | High | Partly backs the "August is always soft" explanation for volume. It does not explain the jump in missed pings. |
| F11 | Before 4.2, responders were pinged for jobs far from them, and nearby responders were sometimes skipped. | – | 3 of 12 | – | Medium | This is the problem the ranking change was meant to solve. A fix for F1 or F3 must not bring it back. |
| | **Console and alerts** | | | | | |
| F2 | Handlers can't easily tell when a callout arrives, and want it made clearer. | 3 of 4 | 2 of 12 | – | High | A candidate improvement that does not depend on why callouts are lost. |
| F5 | Handlers who work evenings and nights want a dark mode. | 1 of 4 | 4 of 12 | – | High | A steady, long-standing request. Not linked to 4.2. |
| F6 | Saved filters sometimes reset silently, and handlers end up reading the wrong list. | 1 of 4 | 4 of 12 | – | High | A small fix: tell handlers when filters reset. |
| F4 | Text and status badges are too small to read at a glance. | 2 of 4 | 2 of 12 | – | High | A low-risk legibility fix to consider. |
| F7 | The capability tag legend is hard to find. | 1 of 4 | 2 of 12 | – | High | Low priority. |
| F12 | Saved filters stay with the computer, not the person, which breaks on shared and second computers. | – | 4 of 12 | – | Medium | A design gap in the 4.2 filter change. |
| F13 | A saved filter that stays on is easy to forget, and handlers miss responders because of it. | – | 2 of 12 | – | Medium | A side effect of the 4.2 filter change. Make the active filter more visible. |
| F14 | Handlers who share cover want a separate sign-in for their colleague. | – | 2 of 12 | – | Medium | An access request, not linked to 4.2. |
| | **Context: how handlers work and what they do about it** | | | | | |
| F8 | Some things already work and are valued: persistent filters, side-by-side coverage cards, the alert chime. | 3 of 4 | 4 of 12 | – | Context | Keep these in mind when changing the console. |
| F9 | Handlers have built workarounds for the problems they described. | 3 of 4 | 3 of 12 | – | Context | Shows what the problems cost handlers day to day. |
| F10 | The problems land on responders: feeling forgotten, exhausted or restless, or standing with a phone in hand. | 3 of 4 | 2 of 12 | – | Context | Shows severity. Worth asking responders directly. |
| | **Out of scope** | | | | | |
| X1 | Supply problems: one requisition queue, unanswered failure reports, poor catalog search. | 1 of 4 | 3 of 12 | – | High | Pass to the Supply team. |

Confidence rule: **High** = measured directly in the ping data, or two or more kinds of source agree and one is quantitative. **Medium** = three or more separate sources, or two that both raised it on their own initiative. **Low** = anything else. **Context** rows carry no rating.

## Open questions

- **Did the 60-second wait cause the misses?** Misses jumped on release day, when the wait was cut from 90 to 60 seconds. The ping data has no answer times, so we can't see how many answers would have landed between 60 and 90 seconds. Needs: Answer times from engineering or the phone app.
- **Why did these four miss so many in release week?** Each missed 4–5 pings that week against at most one a week before. Their travel estimates are accurate and their areas still have work. Needs: Answer times, and anything that sets these four apart (phone, habits, shifts).
- **Is the ranking keeping them down?** After release week they were rarely asked first, even in their own areas. The routing code takes 0.12 off for a missed or turned-down ping, adds only 0.08 for a taken one, and never resets. That would turn one bad week into a lasting drop. This is inference. Needs: Their recent-acceptance scores over time, and the staff engineer who built the ranking.
- **Did anyone get there in time?** The estimated time to arrive rose from about 4.7 to 7.0 minutes, and to about 15 for the slowest 10%, but no arrival or outcome is recorded. Needs: On-scene timestamps and incident outcomes from engineering or support.
- **How well does Dispatch match the closest responder to a call?** Proximity is now 60% of rank but comes from fixed travel-time estimates, not live location, and some estimates are 26–32 minutes off. Handlers complained in July about pings for jobs forty minutes away. Needs: What the estimates are based on, from the staff engineer, and a check against Security Policy 4.1 before considering live location.
- **Is the recovery real?** Acceptance is back to 73%, but the four quiet responders got three pings between them in the last week. Needs: Acceptance reported per responder.

## How long until someone gets there (estimated)

No arrival time is recorded, so this estimates it: time from the callout to the ping that was taken, plus that responder's real average travel time to the callout's area. Release 4.2 weighted distance more heavily, yet the estimated time to arrive went up.

| Week of | Average (min) | Slowest 10% (min) | Callouts nobody took |
|---|---|---|---|
| 29 Jun | 4.6 | 5.5 | 9 |
| 6 Jul | 4.7 | 5.6 | 8 |
| 13 Jul | 4.7 | 5.6 | 5 |
| 20 Jul | 4.7 | 5.5 | 12 |
| 27 Jul | 4.7 | 5.6 | 5 |
| 3 Aug | 4.7 | 5.5 | 4 |
| 10 Aug | 5.1 | 6.4 | 14 |
| 17 Aug | 6.2 | 13.2 | 17 |
| 24 Aug | 6.9 | 14.6 | 16 |
| 31 Aug | 7.0 | 14.9 | 7 |

By area, before vs from 12 Aug: Old Town 2.4 → 13.0 min, Harborside 5.4 → 13.9, Uptown 5.3 → 8.3. Most other areas changed by under half a minute; Eastgate got faster (3.7 → 2.7).

## Ping data by week

| Week of | Callouts | Pings | Taken | Turned down | Missed | Missed % | Nobody took it |
|---|---|---|---|---|---|---|---|
| 29 Jun | 141 | 172 | 132 | 37 | 3 | 1.7% | 9 |
| 6 Jul | 139 | 170 | 131 | 35 | 4 | 2.4% | 8 |
| 13 Jul | 138 | 174 | 133 | 35 | 6 | 3.4% | 5 |
| 20 Jul | 144 | 176 | 132 | 39 | 5 | 2.8% | 12 |
| 27 Jul | 137 | 170 | 132 | 34 | 4 | 2.4% | 5 |
| 3 Aug | 138 | 172 | 134 | 36 | 2 | 1.2% | 4 |
| 10 Aug | 110 | 177 | 96 | 43 | 38 | 21.5% | 14 |
| 17 Aug | 121 | 158 | 104 | 26 | 28 | 17.7% | 17 |
| 24 Aug | 124 | 162 | 108 | 30 | 24 | 14.8% | 16 |
| 31 Aug | 127 | 165 | 120 | 24 | 21 | 12.7% | 7 |

## Pings per responder per week

| Responder | 29 Jun | 6 Jul | 13 Jul | 20 Jul | 27 Jul | 3 Aug | 10 Aug | 17 Aug | 24 Aug | 31 Aug |
|---|---|---|---|---|---|---|---|---|---|---|
| Captain Vantage | 12 | 13 | 12 | 11 | 12 | 12 | 13 | 15 | 17 | 18 |
| Cindermark | 9 | 9 | 8 | 10 | 9 | 9 | 10 | 11 | 12 | 12 |
| Corporal Ashgrove | 10 | 11 | 10 | 9 | 10 | 10 | 10 | 8 | 7 | 7 |
| Farlight | 12 | 12 | 11 | 12 | 13 | 12 | 10 | 3 | 1 | 0 |
| Halfmoon | 11 | 10 | 11 | 12 | 11 | 11 | 11 | 9 | 8 | 8 |
| Ironvale | 8 | 8 | 9 | 8 | 7 | 8 | 9 | 10 | 11 | 12 |
| Meteor Mite | 11 | 12 | 10 | 11 | 12 | 11 | 10 | 4 | 2 | 1 |
| Nightwell | 15 | 14 | 15 | 16 | 15 | 15 | 16 | 18 | 20 | 21 |
| Sgt. Bulwark | 9 | 9 | 10 | 9 | 8 | 9 | 10 | 10 | 11 | 11 |
| Sgt. Falkirk | 10 | 10 | 11 | 10 | 9 | 10 | 11 | 13 | 15 | 16 |
| Stormwrack | 13 | 13 | 12 | 14 | 13 | 13 | 14 | 16 | 18 | 19 |
| The Drift | 6 | 6 | 7 | 6 | 6 | 6 | 7 | 7 | 8 | 8 |
| The Gale | 13 | 12 | 13 | 14 | 13 | 13 | 15 | 17 | 20 | 21 |
| The Longcast | 7 | 7 | 8 | 7 | 7 | 7 | 8 | 8 | 9 | 9 |
| The Undertow | 12 | 11 | 12 | 13 | 12 | 12 | 11 | 4 | 1 | 1 |
| Vesper | 14 | 13 | 15 | 14 | 13 | 14 | 12 | 5 | 2 | 1 |

## Reconstructed score per responder (end of each week)

Rebuilt from the ping data with the rules in `history.py` and `config.py`: +0.08 per ping taken, −0.12 per ping turned down or missed, kept between 0 and 1, never reset, starting at 0.5 on 29 Jun. This is a reconstruction, not Rook's stored score. Since 4.2 the score counts for 25% of rank against 60% for proximity, so a fall from 1.0 to 0 costs as much as being about 19 minutes further from the job.

| Responder | 29 Jun | 6 Jul | 13 Jul | 20 Jul | 27 Jul | 3 Aug | 10 Aug | 17 Aug | 24 Aug | 31 Aug |
|---|---|---|---|---|---|---|---|---|---|---|
| Vesper | 0.88 | 1.00 | 1.00 | 1.00 | 0.88 | 0.96 | 0.68 | 0.28 | 0.04 | 0.00 |
| Farlight | 0.86 | 1.00 | 1.00 | 1.00 | 1.00 | 0.80 | 0.40 | 0.04 | 0.00 | 0.00 |
| The Undertow | 0.86 | 1.00 | 1.00 | 0.96 | 0.92 | 1.00 | 0.32 | 0.04 | 0.00 | 0.00 |
| Meteor Mite | 0.58 | 0.88 | 0.76 | 0.84 | 0.88 | 1.00 | 0.56 | 0.28 | 0.04 | 0.00 |
| Corporal Ashgrove | 0.90 | 1.00 | 0.88 | 1.00 | 0.96 | 1.00 | 0.80 | 0.84 | 0.96 | 1.00 |
| Halfmoon | 0.76 | 0.92 | 0.88 | 0.92 | 0.88 | 0.96 | 0.72 | 0.64 | 0.68 | 1.00 |
| Sgt. Bulwark | 0.82 | 1.00 | 1.00 | 1.00 | 1.00 | 0.76 | 0.56 | 0.96 | 1.00 | 1.00 |
| The Drift | 0.78 | 1.00 | 1.00 | 1.00 | 0.88 | 1.00 | 0.80 | 0.88 | 0.84 | 0.84 |
| The Longcast | 0.66 | 0.82 | 0.96 | 0.88 | 0.88 | 1.00 | 0.72 | 0.96 | 0.88 | 0.96 |
| Cindermark | 0.82 | 0.96 | 0.92 | 0.88 | 0.84 | 1.00 | 0.92 | 0.80 | 0.92 | 0.96 |
| Ironvale | 0.74 | 0.78 | 1.00 | 1.00 | 1.00 | 0.96 | 0.80 | 0.76 | 1.00 | 0.72 |
| Captain Vantage | 1.00 | 0.96 | 0.92 | 1.00 | 0.88 | 0.84 | 0.88 | 0.96 | 0.88 | 0.92 |
| Nightwell | 0.90 | 1.00 | 1.00 | 0.88 | 1.00 | 0.96 | 0.44 | 1.00 | 0.72 | 0.88 |
| Sgt. Falkirk | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 0.88 | 1.00 | 0.76 |
| Stormwrack | 0.84 | 1.00 | 0.96 | 1.00 | 1.00 | 0.96 | 0.56 | 1.00 | 1.00 | 0.76 |
| The Gale | 0.84 | 1.00 | 0.96 | 1.00 | 0.84 | 1.00 | 0.84 | 1.00 | 1.00 | 0.96 |

## Ticket volume by week

| Week of | Lost callout | Quiet phone | Filters | Everything else | Total |
|---|---|---|---|---|---|
| 29 Jun to 3 Aug (6 weeks) | 0 | 0 | 2 | 44 | 46 |
| 10 Aug | 7 | 0 | 3 | 11 | 21 |
| 17 Aug | 3 | 8 | 6 | 10 | 27 |
| 24 Aug | 3 | 12 | 2 | 15 | 32 |
| 31 Aug | 2 | 8 | 2 | 13 | 25 |
| 7 Sep (one day) | 0 | 2 | 0 | 2 | 4 |

## Timeline

| When | What | Source | Evidence |
|---|---|---|---|
| Earlier in 2026 | Not the first time this year, but the closest-run. | Ambrose (I1) | E5 |
| 4 Jul 2026 | Pinged for a job forty minutes away. | Renata Kovač (T7) | E85 |
| 14 Jul 2026 | Pinged for a job across the city. | Beatrice Calloway (T1) | E86 |
| 1 Aug 2026 | Pinged for a part of the city she doesn't work in. | Teresa Alvarez (T4) | E88 |
| 11 Aug 2026 | A nearby responder wasn't the one asked. | Teresa Alvarez (T4) | E89 |
| Aug 2026 | Filter persistence arrived and was noticed immediately. | Ambrose (I1) | E1 |
| 12 Aug 2026 | The Drift's ping switched to someone else as he reached for it, on release morning. | Beatrice Calloway (T1) | E39 |
| Week of 10 Aug 2026 | Missed pings jumped in release week and stay high. | Ping data (P1) | E94 |
| Week of 10 Aug 2026 | The quiet four missed heavily in release week. | Ping data (P1) | E97 |
| 13 Aug 2026 | Ambrose asks for the timing to be checked. | Mr. Ambrose (T2) | E40 |
| 13 Aug 2026 | Filters wiped overnight, twice. | Beatrice Calloway (T1) | E62 |
| 17 Aug 2026 | First quiet-phone ticket. | Linda Pruitt (T10) | E50 |
| ≈19 Aug 2026 ("two weeks ago" on 2 Sep); his ticket 3051 dates the same scene 12 Aug | Responder lost a callout while half dressed. | Ambrose (I1) | E4 |
| Aug 2026 ("sometime in August") | Responder's callout went to someone else before boots were on, in August. | Halloran (I4) | E20 |
| 22 Aug 2026 | Farlight's pings fall to two in a week. | Linda Pruitt (T10) | E51 |
| 22 Aug 2026 | The Undertow's pings fall to five in a week. | Desmond Okafor (T11) | E52 |
| From 24 Aug 2026 | Home-area callouts now go first to someone else. | Ping data (P1) | E100 |
| 29 Aug 2026 | Farlight's first ping in five days was gone before she could answer. | Linda Pruitt (T10) | E48 |
| 30 Aug 2026 | Corporal Ashgrove's pings drop from mid-August. | Yusuf Demir (T12) | E53 |
| From week of 17 Aug 2026 | Four responders collapsed. | Ping data (P1) | E96 |
| 1 Sep 2026 | Farlight's own words, passed on. | Linda Pruitt (T10) | E59 |
| 5 Sep 2026 | The Undertow's first ping in nine days was gone before he could answer. | Desmond Okafor (T11) | E49 |
| 7 Sep 2026 | Halfmoon below normal for three weeks. | Simone Fischer (T5) | E54 |

## Evidence by finding

### F1. Responders lose callouts they were trying to answer. Missed pings went from 1–3% a week to 21.5% in release week and are still 13%. (High)

- **What would settle it:** Answer times for each ping, to see how many came in between 60 and 90 seconds.
- **Caveat:** The ping data shows misses, not why. It has no answer times, so the link to the 60-second wait is still inference.

> “Two weeks ago the young master was halfway into the suit — coat on, one boot on — when it went to somebody else.”
> — Ambrose (I1) · No (volunteered)

> “It wasn't the first time this year, but it was the closest-run I've seen.”
> — Ambrose (I1) · No

> “there was a period where a slower-arriving response of his still landed him the job more often than not, and lately that doesn't seem to hold the way it used to.”
> — Ambrose (I1) · Partly (asked about timing)

> “by the time he's actually got a thumb on the screen — it's gone. Gone to somebody else already.”
> — Dot (I2) · No (volunteered)

> “More than it used to, I'll say that.”
> — Dot (I2) · Yes (asked how often)

> “Bulwark mentioned a callout went to someone else before he'd even got his boots on, a few weeks back.”
> — Halloran (I4) · Yes (closing question)

> “The Drift says he had his thumb on the screen this morning and it switched to someone else.”
> — Beatrice Calloway (T1) · Ticket 3049

> “I would ask that whoever reviews this at least confirm the timing is what it is meant to be, since it felt very fast.”
> — Mr. Ambrose (T2) · Ticket 3051

> “phone buzzed, by the time i unlocked it, gone.”
> — Owen Bramwell (T3) · Ticket 3056

> “The phone buzzed, she unlocked it, and it was gone. She says it has happened more than once lately.”
> — Teresa Alvarez (T4) · Ticket 3060

> “Halfmoon says she had her thumb on the screen last night and it switched to someone else.”
> — Simone Fischer (T5) · Ticket 3063

> “Nightwell had her phone in her hand when a ping came in last night. By the time she opened it, the job had gone to someone else.”
> — Marjorie Sung (T6) · Ticket 3064

> “phone buzzed, by the time i unlocked it, gone.”
> — Renata Kovač (T7) · Ticket 3085

> “The Longcast says he had his thumb on the screen yesterday afternoon and it switched to someone else.”
> — Graham Petrov (T8) · Ticket 3099

> “The phone buzzed, he unlocked it, and it was gone. He says it has happened more than once lately.”
> — Farid Haddad (T9) · Ticket 3121

> “Something finally came in for Farlight last night, the first in five days, and it was gone before she could answer. Given how long she had been waiting, this landed badly.”
> — Linda Pruitt (T10) · Ticket 3118

> “Something finally came in for The Undertow this afternoon, the first in nine days, and it was gone before he could answer.”
> — Desmond Okafor (T11) · Ticket 3148

> “Missed: 1–3% of pings a week before 12 Aug; 21.5% in release week; then 17.7%, 14.8% and 12.7%.”
> — Ping data (P1) · Ping data

> “Callouts nobody took: 4–12 a week before; 14, 17, 16 and 7 a week after.”
> — Ping data (P1) · Ping data

> “In release week Vesper, Farlight and Meteor Mite each missed 4 pings and The Undertow missed 5, against at most one a week before.”
> — Ping data (P1) · Ping data

### F3. Four responders have gone almost silent: Vesper, Farlight, The Undertow and Meteor Mite, from 11–14 pings a week to 0–1. (High)

- **What would settle it:** Their recent-acceptance scores before and after 12 Aug, from engineering.
- **Caveat:** Tickets pointed at the wrong four: Halfmoon and Corporal Ashgrove dipped only from 11 to 8 and 10 to 7. Vesper and Meteor Mite, the hardest hit, appear only in the interviews.

> “there have been stretches, more than one, where the phone just sits there and sits there”
> — Dot (I2) · Yes (asked about the other side)

> “I hadn't really put those two things next to each other before”
> — Dot (I2) · Follow-up

> “Meteor Mite's been texting me all week asking if something's broken because it's so quiet... And The Gale hasn't stopped, like, at all, same week, same city.”
> — Kip (I3) · No (raised on his own; designer asked a follow-up)

> “all the way to one side or all the way to the other, no middle.”
> — Kip (I3) · Yes (asked if it was new)

> “Something finally came in for Farlight last night, the first in five days, and it was gone before she could answer. Given how long she had been waiting, this landed badly.”
> — Linda Pruitt (T10) · Ticket 3118

> “Something finally came in for The Undertow this afternoon, the first in nine days, and it was gone before he could answer.”
> — Desmond Okafor (T11) · Ticket 3148

> “Farlight's phone has not gone off in three days, which is not like her at all.”
> — Linda Pruitt (T10) · Ticket 3068

> “two pings in the last week against a usual twelve.”
> — Linda Pruitt (T10) · Ticket 3089

> “five pings in the last week against a usual twelve.”
> — Desmond Okafor (T11) · Ticket 3088

> “Corporal Ashgrove had seven pings this past week. He used to get about ten. It has been going down since mid August and I cannot find a reason on our side.”
> — Yusuf Demir (T12) · Ticket 3126

> “Halfmoon had eight pings last week against a usual eleven, and eight the week before. That is three weeks below normal now.”
> — Simone Fischer (T5) · Ticket 3155

> “The Undertow's phone has not gone off in seven days, which is not like him at all.”
> — Desmond Okafor (T11) · Ticket 3139

> “Pings a week, week of 3 Aug vs week of 31 Aug: Vesper 14 → 1, Farlight 12 → 0, The Undertow 12 → 1, Meteor Mite 11 → 1.”
> — Ping data (P1) · Ping data

> “In release week Vesper, Farlight and Meteor Mite each missed 4 pings and The Undertow missed 5, against at most one a week before.”
> — Ping data (P1) · Ping data

> “Halfmoon 11 → 8 and Corporal Ashgrove 10 → 7 pings a week.”
> — Ping data (P1) · Ping data

> “The Gale 13 → 21, Nightwell 15 → 21, Stormwrack 13 → 19, Captain Vantage 12 → 18, Sgt. Falkirk 10 → 16 pings a week.”
> — Ping data (P1) · Ping data

> “The Gale went from 13 to 21 pings a week while Meteor Mite, in the same area, went from 11 to 1.”
> — Ping data (P1) · Ping data

### F15. The quiet four are skipped even for callouts in their own areas, which have as much work as before. (High)

- **What would settle it:** None needed for the fact. The cause is the open question.
- **Caveat:** Their areas' callouts dipped in mid-August but were back to normal by late August.

> “First ping for a callout in their home area, before 12 Aug vs from 24 Aug: Vesper in Old Town 61 → 3, Farlight in Uptown 44 → 0, The Undertow in Harborside 50 → 2, Meteor Mite in Eastgate 43 → 1 (The Gale got 28).”
> — Ping data (P1) · Ping data

> “Callouts a week in late August: Old Town 12–14, Uptown 10, Harborside 10–11, Eastgate 16–17, close to their July levels.”
> — Ping data (P1) · Ping data

### F16. The headline acceptance rate is recovering, but partly because the four quiet responders are hardly asked any more. (High)

- **What would settle it:** Acceptance with and without the quiet four.
- **Caveat:** Inference from the data. The rate rose from 54% to 73% while the four got three pings between them in the last week.

> “Accepted pings: 75–78% a week before; 54% in release week, then 66%, 67% and 73%. In the last week the four quiet responders got 3 pings between them.”
> — Ping data (P1) · Ping data

### F17. Travel-time estimates are badly wrong for three responders, but that doesn't explain who went quiet. (High)

- **What would settle it:** Engineering can say why three responders' estimates are 26–32 minutes too long.
- **Caveat:** Two of the three, The Gale and Sgt. Falkirk, gained pings. The quiet four mostly have accurate estimates.

> “The system overestimates travel time by 32 minutes on average for Vesper, 27 for The Gale and 26 for Sgt. Falkirk, and by under a minute for everyone else.”
> — Ping data (P1) · Ping data (travel_times)

> “The Gale and Sgt. Falkirk gained pings despite bad estimates. Farlight, The Undertow and Meteor Mite lost pings with accurate ones.”
> — Ping data (P1) · Ping data (travel_times)

### F18. Fewer callouts came in from mid-August: about 139 a week before, 110–127 after. (High)

- **What would settle it:** Callout volume for August last year.
- **Caveat:** Only ten weeks of data, so no seasonal baseline.

> “Callouts a week: 137–144 before; 110, 121, 124 and 127 after.”
> — Ping data (P1) · Ping data (callouts)

### F11. Before 4.2, responders were pinged for jobs far from them, and nearby responders were sometimes skipped. (Medium)

- **What would settle it:** Ping data from June and July: how far pinged responders were from the job.
- **Caveat:** Six tickets from three handlers. The ping data shows most home-area callouts did go to the local responder first before 4.2, so this was the exception, not the rule.

> “That is a good forty minutes from where he lives in Southport, and he said no. Does Rook only look at who is free, or does it consider where people are?”
> — Renata Kovač (T7) · Ticket 3005

> “He was at home in Greenway and the job was across the city.”
> — Beatrice Calloway (T1) · Ticket 3017

> “I told him to leave it, as it is nowhere near Southport.”
> — Renata Kovač (T7) · Ticket 3034

> “She had to open the app afterwards to find out it was in Harborside, a part of the city she does not work in.”
> — Teresa Alvarez (T4) · Ticket 3036

> “The crew rang me afterwards because The Undertow is based right by there and they had expected to hear from him.”
> — Teresa Alvarez (T4) · Ticket 3048

### F2. Handlers can't easily tell when a callout arrives, and want it made clearer. (High)

- **What would settle it:** Ask what handlers do today when a callout arrives and they are away from the screen, and how many are affected.
- **Caveat:** Several different asks: live callouts harder to miss (Ambrose), notify the handler too (Dot), a distinct sound per responder or per alert type (Kip and two tickets).

> “I would want whatever tells me a callout is live to be harder to miss, not easier.”
> — Ambrose (I1) · No

> “maybe something that tells me too, not just him, when something's come in”
> — Dot (I2) · Yes (asked for one change)

> “right now Mite and Gale both just go "bing" and I have to actually look to know which one.”
> — Kip (I3) · No

> “Every alert on the console makes the same sound, so I have to look up every time to see what it is.”
> — Marjorie Sung (T6) · Ticket 3037

> “A callout and a system warning make the same noise on my console, so I have to check the screen every time.”
> — Owen Bramwell (T3) · Ticket 3135

### F5. Handlers who work evenings and nights want a dark mode. (High)

- **What would settle it:** Count how many handlers work evenings or nights.
- **Caveat:** Requests start in July, before the release.

> “Dark mode is the thing that actually changes my night.”
> — Kip (I3) · No (raised unprompted, twice)

> “I work nights and it is the brightest thing in the room by a long way. I have turned my screen down as far as it goes.”
> — Marjorie Sung (T6) · Ticket 3022

> “Working from 10pm to 6am with a white screen is hard on the eyes.”
> — Yusuf Demir (T12) · Ticket 3033

> “the white background is tiring after a few hours. A dark theme would help.”
> — Simone Fischer (T5) · Ticket 3113

> “the white screen is the brightest light in our office, even with the brightness turned right down.”
> — Farid Haddad (T9) · Ticket 3125

### F6. Saved filters sometimes reset silently, and handlers end up reading the wrong list. (High)

- **What would settle it:** Engineering can confirm whether console updates clear saved filters.
- **Caveat:** Handlers assume updates cause the resets. Nobody has confirmed it.

> “It arrived with the August release and I noticed within the hour.”
> — Ambrose (I1) · Yes (asked about filters)

> “I'd rather it warned me the filter had reset than simply reset it.”
> — Ambrose (I1) · Follow-up question

> “Twice now my saved filters have been wiped overnight. I assume there was an update. I would rather it told me than quietly reset.”
> — Beatrice Calloway (T1) · Ticket 3052

> “I did not notice for a while and was looking at the wrong list. Could it warn me when that happens?”
> — Simone Fischer (T5) · Ticket 3072

> “A message when filters reset would have saved me.”
> — Teresa Alvarez (T4) · Ticket 3080

> “It looks like they reset when the console updates. A short message saying so would help.”
> — Desmond Okafor (T11) · Ticket 3142

### F4. Text and status badges are too small to read at a glance. (High)

- **What would settle it:** Ask more handlers, and note how far from the screen they sit.
- **Caveat:** Interviewees answered direct questions. The tickets name the same badges: engaged and available are hard to tell apart.

> “at a glance I sometimes cannot tell engaged from available without leaning in.”
> — Ambrose (I1) · Yes (asked for one change)

> “from a normal standing distance I sometimes can't tell if something's changed unless I lean right in”
> — Dot (I2) · Yes (asked about layout)

> “The engaged and available badges are hard to tell apart unless I lean right in to the screen.”
> — Graham Petrov (T8) · Ticket 3016

> “The Engaged and Available badges look almost the same from where I sit.”
> — Owen Bramwell (T3) · Ticket 3150

### F7. The capability tag legend is hard to find. (High)

- **What would settle it:** None needed.
- **Caveat:** Everyone who raised it called it occasional.

> “It sits in a drawer off the responder detail panel and I open it perhaps once a fortnight”
> — Ambrose (I1) · Yes (asked what he hunts for)

> “I only need it now and then, but when I do I can never remember where it lives.”
> — Farid Haddad (T9) · Ticket 3044

> “it sits inside the responder detail panel and I always forget the route. A link from the tag itself would be easier.”
> — Beatrice Calloway (T1) · Ticket 3095

### F12. Saved filters stay with the computer, not the person, which breaks on shared and second computers. (Medium)

- **What would settle it:** Engineering can confirm where filters are saved.
- **Caveat:** Tickets only.

> “The filters I save on one do not appear on the other.”
> — Owen Bramwell (T3) · Ticket 3050

> “it kept the ones from my colleague's shift, not mine. We share a computer.”
> — Marjorie Sung (T6) · Ticket 3054

> “Do saved filters stay on the computer they were set on?”
> — Graham Petrov (T8) · Ticket 3093

> “on our shared desk computer it loads whoever used it last. Can filters follow the person who signs in?”
> — Teresa Alvarez (T4) · Ticket 3123

### F13. A saved filter that stays on is easy to forget, and handlers miss responders because of it. (Medium)

- **What would settle it:** Ask whether other handlers have started a shift with an old filter on.
- **Caveat:** Tickets only, two handlers.

> “Now that filters stay on between sessions, I sometimes forget one is on. The small badge showing a filter is active is easy to miss.”
> — Marjorie Sung (T6) · Ticket 3069

> “twice this week I started a shift with one still active and missed responders because of it.”
> — Renata Kovač (T7) · Ticket 3132

### F14. Handlers who share cover want a separate sign-in for their colleague. (Medium)

- **What would settle it:** Count how many handlers share cover.
- **Caveat:** Two identical tickets.

> “My colleague covers for me two nights a week. Can she have her own sign-in for Ironvale's account rather than using mine?”
> — Teresa Alvarez (T4) · Ticket 3061

> “My colleague covers for me two nights a week. Can she have her own sign-in for Stormwrack's account rather than using mine?”
> — Renata Kovač (T7) · Ticket 3149

### F8. Some things already work and are valued: persistent filters, side-by-side coverage cards, the alert chime. (Context)

- **What would settle it:** Ask more handlers what they would not want changed.
- **Caveat:** Each praise comes from a different handler, so this is a list, not an agreement.

> “it was the difference between opening the console and immediately being at work, versus opening it and doing five minutes of housekeeping before I could actually look at anything.”
> — Ambrose (I1) · Yes (asked about filters)

> “I like that I don't have to tab between them.”
> — Kip (I3) · Yes (asked about layout)

> “A little chime, and it's a good chime, I don't mind it.”
> — Dot (I2) · Yes (asked about notifications)

> “Having the console keep my filters has saved me a few minutes every shift.”
> — Renata Kovač (T7) · Ticket 3070

> “Setting them up was the first job of every shift.”
> — Graham Petrov (T8) · Ticket 3108

> “I set the same three filters every single shift.”
> — Yusuf Demir (T12) · Ticket 3006

> “It takes five minutes each time. Could the console remember them?”
> — Farid Haddad (T9) · Ticket 3015

### F9. Handlers have built workarounds for the problems they described. (Context)

- **What would settle it:** Ask what other handlers and responders do in the same situations.
- **Caveat:** Workarounds were mentioned in passing, not explored.

> “I've started telling him to just leave the phone in his pocket all evening instead of upstairs”
> — Dot (I2) · No

> “I'll hear it buzz on the counter before he does, and I'll shout up”
> — Dot (I2) · No

> “hang in there, it'll pick up”
> — Kip (I3) · No

> “I've tried the OS-level color filter trick, it makes the whole thing look sick, like everything's got a fever.”
> — Kip (I3) · No

> “I heard about it after the fact, from him, not from the console, because by the time I'd have noticed anything the listing had already moved on.”
> — Ambrose (I1) · No

> “I'd rather trust it than keep double-checking it.”
> — Ambrose (I1) · No

> “I have checked her availability and everything is set to available. Nothing looks wrong on our side. Could someone check yours?”
> — Linda Pruitt (T10) · Ticket 3068

> “My colleague covers for me two nights a week. Can she have her own sign-in for Ironvale's account rather than using mine?”
> — Teresa Alvarez (T4) · Ticket 3061

> “I work nights and it is the brightest thing in the room by a long way. I have turned my screen down as far as it goes.”
> — Marjorie Sung (T6) · Ticket 3022

### F10. The problems land on responders: feeling forgotten, exhausted or restless, or standing with a phone in hand. (Context)

- **What would settle it:** Responder interviews.
- **Caveat:** Handlers describing how their responders feel, not the responders themselves.

> “It wasn't the first time this year, but it was the closest-run I've seen.”
> — Ambrose (I1) · No

> “Mite thinks Mite's been forgotten. Gale's exhausted.”
> — Kip (I3) · No

> “And he just sort of stands there in the kitchen holding the phone.”
> — Dot (I2) · No

> “He gets restless if he's home too long”
> — Dot (I2) · Yes (asked if quiet weeks worry her)

> “Something finally came in for Farlight last night, the first in five days, and it was gone before she could answer. Given how long she had been waiting, this landed badly.”
> — Linda Pruitt (T10) · Ticket 3118

> “nothing again this week. starting to wonder if im still even in the system.”
> — Linda Pruitt (T10) · Ticket 3128

> “nothing again this week. starting to wonder if im still even in the system.”
> — Desmond Okafor (T11) · Ticket 3129

> “She has started asking me every day whether something is broken. I do not know what to tell her.”
> — Linda Pruitt (T10) · Ticket 3111

### X1. Supply problems: one requisition queue, unanswered failure reports, poor catalog search. (High)

- **What would settle it:** Not a Dispatch question.
- **Caveat:** Tickets raise the same Supply problems Halloran did. Includes one positive: maintenance scheduling now avoids busy weeks.

> “it sat waiting on a quartermaster signature for eleven days.”
> — Halloran (I4) · No (raised first)

> “I file a failure report and it goes into a void.”
> — Halloran (I4) · Yes

> “If I don't know the exact item name I'm not finding it.”
> — Halloran (I4) · Yes

> “It's gotten smarter about not booking maintenance into a week he's likely to be out”
> — Halloran (I4) · Yes

> “Searching the equipment catalog for "plate" gives me forty results and most of them have nothing to do with armor.”
> — Graham Petrov (T8) · Ticket 3001

> “the priority field on the requisition does not seem to change how quickly it moves.”
> — Linda Pruitt (T10) · Ticket 3025

> “it is still waiting for a quartermaster to sign it.”
> — Yusuf Demir (T12) · Ticket 3071

## Appendix: source register

| ID | Kind | Source | Role | Date | Detail |
|---|---|---|---|---|---|
| I1 | Interviews | Ambrose | Handler | 2 Sep 2026 | 34 min · Captain Vantage |
| I2 | Interviews | Dot | Handler | 3 Sep 2026 | 41 min · Vesper |
| I3 | Interviews | Kip | Handler | 4 Sep 2026 | 29 min · Meteor Mite, The Gale |
| I4 | Interviews | Halloran | Handler, also runs the gear cage | 5 Sep 2026 | 38 min · Sgt. Bulwark |
| T1 | Tickets | Beatrice Calloway | Handler | 29 Jun–7 Sep 2026 | 13 tickets · The Drift |
| T2 | Tickets | Mr. Ambrose | Handler (also interviewed as I1) | 13 Aug 2026 | 1 ticket · Captain Vantage |
| T3 | Tickets | Owen Bramwell | Handler | 29 Jun–7 Sep 2026 | 11 tickets · Sgt. Falkirk |
| T4 | Tickets | Teresa Alvarez | Handler | 29 Jun–7 Sep 2026 | 15 tickets · Ironvale |
| T5 | Tickets | Simone Fischer | Handler | 29 Jun–7 Sep 2026 | 15 tickets · Halfmoon |
| T6 | Tickets | Marjorie Sung | Handler | 29 Jun–7 Sep 2026 | 12 tickets · Nightwell |
| T7 | Tickets | Renata Kovač | Handler | 29 Jun–7 Sep 2026 | 13 tickets · Stormwrack |
| T8 | Tickets | Graham Petrov | Handler | 29 Jun–7 Sep 2026 | 11 tickets · The Longcast |
| T9 | Tickets | Farid Haddad | Handler | 29 Jun–7 Sep 2026 | 10 tickets · Cindermark |
| T10 | Tickets | Linda Pruitt | Handler | 29 Jun–7 Sep 2026 | 19 tickets · Farlight |
| T11 | Tickets | Desmond Okafor | Handler | 29 Jun–7 Sep 2026 | 21 tickets · The Undertow |
| T12 | Tickets | Yusuf Demir | Handler | 29 Jun–7 Sep 2026 | 14 tickets · Corporal Ashgrove |
| P1 | Ping data | Ping data | rook-database: pings, callouts, responders, travel_times | 29 Jun–6 Sep 2026 | 1,696 pings · 1,319 callouts · 16 responders |

The charts, full evidence log and gaps table are on the page.
