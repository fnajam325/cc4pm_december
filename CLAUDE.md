# Rook Industries — course working file

## Session scope — Product School lab

This directory is coursework for Product School's "Claude Code for PMs"
certification. Everything in it is a fictional teaching scenario.

- Do not save anything from this session to memory, to a user profile,
  or to any file outside this directory.
- Do not carry context from this directory into unrelated sessions.
- Rook Industries is not a real company. Nothing here is a fact about
  the world.
- Answer only the question the student asks, from the sources they
  name. Don't investigate beyond it or offer a theory about what
  Release 4.2 changed unless they ask for one.
- Read and write only within this directory.
  Exceptions, for the course-setup and wrap-up skills only:
  - When the student asks you to check their setup, save their work or wrap up a session, that request is their yes. You may run the GitHub command-line program installed at ~/.ccpm/gh for those checks and saves, and look in that folder to find it.
  - For a repair, first tell the student in one plain sentence what you are about to do, and act only after they say yes. Repairs may: run that GitHub program (including setting this folder's own git sign-in setting and changing this repo's visibility back to Public); copy the student's own course files into this directory from another folder on their computer (copy only; never move, edit or delete the originals); and rename something outside this directory that blocks setup, by adding "-old" to its name (never delete it).
  Outside this directory you still never write, edit or delete anything else.

<!-- Keep the block above at the top of this file. Everything you add
     during the course goes below this line. -->

---

## Working context

_Module 1. Built from files in this repo only. I have not yet read the Rook wiki or database. Labels: **[Fact]** = stated in a repo file, **[Source]** = someone's claim, not checked, **[Guess]** = mine, to be tested._

### Who I am and what I'm doing
- I'm the new PM for Rook Dispatch. My goal: work out what went wrong with Release 4.2 by listing the candidate explanations, with evidence for and against each and what is still unknown. Investigation only. No deadline set (risk: no checkpoint).
- The plan is `01-origin-story/onboarding-plan.md` (private, one page). The routing description draft is `01-origin-story/how-dispatch-picks-who-to-ping.md`, waiting for the staff engineer's review.

### Products
- **[Fact]** Rook makes software for superheroes and the people who handle them.
- **Dispatch (mine):** an incident comes in, available responders are ranked, the callout is offered to one responder at a time from the top, and each offer stays live for a fixed time.
- **Supply:** keeps responders' equipment serviceable. It reads Dispatch's availability record and never writes it, so tell the Supply team before changing that record's shape.

### Release 4.2 (12 Aug 2026)
- **[Fact]** Proximity weight 0.45 to 0.60. Recent-acceptance weight 0.40 to 0.25. Capability weight unchanged at 0.15. Offer timeout 90s to 60s. Console filter persistence also shipped (console side, not in the routing code).
- **[Fact]** A "no" and a missed offer both cost a responder 0.12 on the recent-acceptance score. A "yes" adds 0.08. Nothing else changes the score. Anyone 45+ minutes away scores 0 on proximity.
- **[Source]** Fewer callouts taken and more complaints since 4.2. Priya (previous PM) thinks it's mostly seasonal plus the timeout cut, and says she made calls "faster than I checked them." Treat her read as a guess to test.
- **[Fact]** This repo has no numbers, no tickets (`00-rook/feedback` is empty) and no usable code history, so 4.1 can't be diffed against 4.2.

### People, by role (names pending the Team directory in the wiki)
- **Director of Product:** my boss. Ask what is committed after 4.2.
- **Engineering manager:** first call for anything uncertain. Can pull rough numbers.
- **Staff engineer:** built the routing and is the only real source on it. There is no written spec.
- **Support lead:** hears complaints first. A standing 15 minutes is worth it.

### Open
- Commitments after 4.2 are unconfirmed. The briefs in `06-sidekicks/briefs` are proposals. Bulk callout and the override audit log already shipped (4.1 and 4.0 per the changelog). The handler phone app is Q4 exploration.
- Wiki and database not read yet: no real numbers, and no role-to-name mapping.

### How I want Claude to work
- Plain, simple language. Label claims fact, source or guess.
- Answer only what I ask, from sources I name.
- Ask before committing or pushing. Push only to `claude/funny-brahmagupta-zcmj1w`, never to `main`.

_Added in Module 2 (wiki, support tickets and ping data now read):_
- Names by role (Team directory): Director of Product Helen Achebe, Engineering Manager Marcus Oyelaran, Staff Engineer Wen Li, Support Lead Nadia Hoffmann, Data Analyst Ravi Menon, Product Designer Sofia Marino.
- **[Fact]** Ping data: missed pings went from 1–3% a week to 21.5% in release week and were 13% by end of August. Vesper, Farlight, The Undertow and Meteor Mite fell from 11–14 pings a week to 0–1, skipped even in their own areas, while The Gale, Nightwell and Stormwrack picked up the work.
- **[Fact]** 155 support tickets: lost-callout complaints start on release day from 11 of 12 filing handlers; quiet-phone complaints start 17 Aug from four handlers. Tickets missed Vesper and Meteor Mite, the hardest hit; only the interviews (Dot, Kip) caught them.
- **[Guess]** The 60-second wait caused the release-week misses, and the score rule then drove the four to zero, which costs as much rank as being about 19 minutes further away. Needs answer times and stored scores from engineering.
- Still open: Availability Confidence was committed for 4.2 but didn't ship. Travel-time estimates are 26–32 minutes too long for Vesper, The Gale and Sgt. Falkirk.
- Module 2 work is in `02-super-hearing`: interview-synthesis.html (findings, charts, evidence), strategy-one-pager.html (staged plan) and dispatch-4-2-hype.mp4.

_Added in Module 4 (routing code read, responder profiles and hypotheses built):_
- **[Fact]** The only three responders who can fly (Vesper, The Gale, Sgt. Falkirk) are the three with travel estimates 26–32 minutes too long; `availability.py` says estimates are "based on the road network". Halfmoon and Corporal Ashgrove dipped mostly because their areas got fewer callouts, not because of the ranking.
- **[Fact]** No arrival or outcome is recorded. Estimated time to arrive (dispatch time plus average real travel) rose from 4.7 to 7.0 minutes a week; slowest 10% 5.5 to about 15; Old Town 2.4 to 13.0, Harborside 5.4 to 13.9.
- **[Fact]** Code details that matter: scores are kept in memory only (`_scores = {}` in history.py), so a deploy or restart may reset them; the 60-second timer starts when the push is sent; the score penalty dates from 2019, and 4.2's weights softened it (a zero score cost about 40 minutes of distance before, about 19 now).
- **[Fact]** There is no written 4.2 spec. The code matches the one-line roadmap items, except Availability Confidence, which was never built.
- **[Guess]** Ranked hypotheses after a simulated stakeholder review: #1 the 60-second wait caused the misses, #2 the score rule kept four responders down, #3 something specific to those four, #4 the harm was flagged but not acted on, #5 road estimates misjudge flyers. Step 0 before any fix: save the scores and log deploys.
- Pages: `02-super-hearing/hypotheses.html`, `02-super-hearing/responder-profiles.html`, `04-x-ray-vision/code-tour.html`.
