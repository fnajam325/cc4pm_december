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

- Release 4.2 (12 Aug) cut the ping wait from 90 to 60 seconds and reweighted ranking (proximity 0.45 → 0.60, recent acceptance 0.40 → 0.25). No written rationale exists; Marcus's 14 Aug question about it is still unanswered.
- Ping data (rook-database): missed pings went from 1–3% a week to 21.5% in release week and were 13% by end of August. Vesper, Farlight, The Undertow and Meteor Mite fell from 11–14 pings a week to 0–1, skipped even in their own areas, while The Gale, Nightwell and Stormwrack picked up the work.
- Support tickets (155): lost-callout complaints start on release day from 11 of 12 handlers; quiet-phone complaints start 17 Aug from four handlers. Tickets missed Vesper and Meteor Mite, the hardest hit; only the interviews (Dot, Kip) caught them.
- Working hypothesis, unconfirmed: the 60-second wait caused the misses, and the score rule (+0.08 taken, −0.12 missed or declined, no reset) drove the four to zero, which costs as much rank as being about 19 minutes further away. Needs answer times and stored scores from engineering.
- Still open: Availability Confidence was committed for 4.2 but didn't ship; travel-time estimates are 26–32 minutes too long for Vesper, The Gale and Sgt. Falkirk.
- Work so far is in 02-super-hearing: interview-synthesis.html (findings, charts, evidence), strategy-one-pager.html (staged plan) and dispatch-4-2-hype.mp4.
