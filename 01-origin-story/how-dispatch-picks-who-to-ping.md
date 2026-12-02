# How Dispatch decides who gets pinged

_Draft for review by the staff engineer who built it. Written from the routing code in `00-rook/code/dispatch-routing` and its changelog, as of Release 4.2 (12 Aug 2026). The code has no written spec, so this is my reading of it, not a confirmed description._

## In one paragraph

When an incident comes in, Dispatch takes everyone who is marked available in the region and gives each person a score. It sorts them from highest to lowest and offers the callout to the top person first. If that person says no, or doesn't answer in time, Dispatch offers it to the next person, and keeps going down the list until someone says yes. Ranking only decides the order. Nobody who is available is left off the list.

## The score

Each responder's score is made of three parts. Each part is a number from 0 to 1, multiplied by a weight.

| Part | What it measures | Weight in 4.2 | Weight in 4.1 |
|---|---|---|---|
| Proximity | How quickly they can reach the incident | 0.60 | 0.45 |
| Recent acceptance | How often they've said yes to offers lately | 0.25 | 0.40 |
| Capability match | Whether they have the skills the incident needs | 0.15 | 0.15 |

The weights add up to 1.0 in both releases.

**Proximity.** It's based on estimated travel time (not straight-line distance, since 4.1). Someone practically at the incident scores 1.0. The score falls steadily as travel time rises, and anyone 45 minutes or more away scores 0.

**Recent acceptance.** It's a running score between 0 and 1. Everyone starts at 0.5.
- A "yes" adds 0.08.
- A "no" subtracts 0.12.
- A missed offer (they didn't answer before the timeout) subtracts 0.12. The code treats a "no" and a missed offer the same way.
- Nothing else changes the score. A 2019 note in the code asks whether it should drift back toward 0.5 over time. That was never decided or built.

**Capability match.** It's the share of the incident's required skills the responder has. If the incident needs no particular skills, everyone scores 1.0.

## The offer

Dispatch offers the callout to one responder at a time, from the top of the list. Each offer stays on their phone for 60 seconds (90 seconds before 4.2). If they accept, the incident is assigned to them and we stop. If they decline, or the 60 seconds run out, we move to the next person.

## What changed from 4.1 to 4.2

1. Proximity weight: 0.45 to 0.60.
2. Recent-acceptance weight: 0.40 to 0.25.
3. Offer timeout: 90s to 60s.

Nothing else in the routing code is listed as changed, but the repo has one commit, so I couldn't confirm that against the code history.

## What Dispatch does not do

- It doesn't decide whether someone gets asked. Everyone available is on the list.
- It doesn't change anyone's availability. Responders or their handlers set that in the app.
- The score uses only the three parts above. Availability decides who is on the list, but it isn't part of the score.

## Who depends on this

Rook Supply reads the availability record that Dispatch writes, so it can schedule equipment servicing for quiet windows. Supply only reads it. If the shape of that record changes, tell the Supply team before shipping.

## Open questions for the staff engineer

- Is the recent-acceptance score meant to recover on its own? If so, how?
- Why 45 minutes for the proximity cutoff, and is the sharp cutoff intended?
- Should a "no" and a missed offer cost the same?
- Does anything outside this repo (for example the real travel-time service) change how proximity behaves?
- Can the real commit history confirm that nothing besides the weights and the timeout changed in 4.2?
