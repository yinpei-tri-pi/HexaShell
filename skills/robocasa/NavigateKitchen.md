# NavigateKitchen
## Judging
- Done when the base stands in front of the named fixture, facing it squarely; it ends the
  moment that holds, even mid-drive. Only the base counts. In our successes the base's centre
  ended 0.5-0.8 m from the fixture's centre, 0.7-0.9 m for a fridge, 0.4-0.6 m for a stand
  mixer (25 eps); Flow 4 gives the pose.
- The named kind is the only one in the kitchen. "stove" = a range or a cooktop; a hood or a
  microwave hung over the stove: the stove below it. Goals lay up to ~5 m away.

## Flow
1. Read the start pictures (no steps). Name it by its look before measuring: a toaster oven
   (glass door, round knobs) is not the microwave (dark window, keypad, no knobs; built into a
   tall cabinet or hung over the stove) - taken for it, it cost the episode (2 eps). Toaster:
   small, slots on top, no door.
2. In view: `robot.measure` it in two views; no `search`. Clear floor to it: System1 `go to the
   <fixture>` (14 of 25 successes by System1 alone, 83-232 steps). Across an island, or 3 m+:
   drive yourself from the start - one leg down the open aisle past the island's end, then
   `robot.drive(to=(x, y), heading=h)` to the goal. There System1's search and go turned away
   or back (2 eps, 120-145 steps), and both ran out of steps in the last metre.
3. Not in view: one System1 `search for the <fixture>`. Still not seen: no `continue to search`
   (10 of 11 times the fixture was found by hand after it anyway). Look yourself the ways not
   seen yet, behind included: `robot.drive(turn=90)`, `turn=-90`, `turn=180` (~40 steps per 90
   degrees); a turn BLOCKED beside a counter: 0.3 m sideways away from it first (5 eps). Both
   misses (2 eps) had the fixture behind the start or on the side System1 had not turned to.
   Then drive 1-2 m down the open aisle toward unseen counters and look again.
4. Goal: two `robot.to_world` points on the front edge of the counter (or fridge) under it give
   its line; the base 0.25 m (fridge 0.35 m) out from it, opposite the MEASURED centre F,
   heading facing the line (prior tool, 46 of 50; 3 eps). One `robot.drive(to=...,
   heading=...)` when no counter or island lies on the straight line; else an aisle leg first.

## Common failures and fixes
- At the right fixture, 6 nudges of 0.2-0.5 m around a stand mixer never ended it (1 ep, 120
  steps): after two poses as in 4, check the fixture's identity again instead of nudging.
- Wall shelves: look at the upper part of each wall first, then tilt the wrist up (prior tool).

## Typical step costs
- Horizon 450. Successes 83-446: 83-366 when System1's first search showed it (18 eps),
  254-446 after a search by hand (7 eps). Turns of 90 degrees 36-42 steps; legs ~55 steps per
  metre; a final `to=` of 0.2-0.5 m 15-51.
