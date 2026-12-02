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
