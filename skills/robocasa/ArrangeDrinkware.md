# ArrangeDrinkware

## Judging
- Done when the pitcher and the cup both rest on the dining counter (the one with stools or chairs
  along it) and the hand has moved well away from both, at once. The spot, the order and the gap
  between them do not matter; let each go standing, its bottom on the counter.
- In 1 ep the sink counter was itself part of the dining counter: done at the first step.
- Still running: one is still on the sink counter or in the fingers, or the hand is still at it.

## Flow
1. Priors (2 eps): both stand on the counter beside the sink, in reach of the start pose (the cup
   ~0.36 m left of the pitcher, 1 ep); the dining counter, an island with stools, ~1.6 m behind.
2. Pitcher: System1 `reach to the pitcher`, `grasp the pitcher`, `lift the pitcher` (1 of 1 each).
   It took the handle (2.8 cm, 1.5-1.7 cm while carried): a pitcher's body is wider than the
   fingers open, so check the hold is on the handle or the wall.
3. `carry the pitcher to the dining counter`: System1 drove and turned the base there itself (171
   degrees, 1.5 m, 71 steps; the same for the cup, 1 ep). Then System1 lower, release, retract.
4. Back to the cup; by hand it is one `robot.drive(to=(x, y), heading=0)` to a point 0.3-0.35 m
   behind it, square to the counter (70 steps, 1 ep). System1 reach, grasp (the wall, 0.8-0.9 cm),
   lift.
5. Carry as for the pitcher; `lower the cup onto the dining counter next to the pitcher` stopped
   ~11 cm high: one `continue to` set it down (1 ep). Release; the retract ended the episode.

## Common failures and fixes
- None in the pilot. If the carry moves only the hand (it did so in BeverageOrganization's pilot from
  a counter like this, 2 eps): `search for the dining counter`, then `go to the dining counter`; else
  drive yourself: straight back 0.3-0.4 m first (turns next to a counter were BLOCKED in 6 eps of
  this family's pilots), then short legs that turn a little each, the hold checked after every leg.
- Before the release, look that the bottom is on the counter, not above it (System1's lowering
  stopped high here and in 3 of 3 DateNight lowerings).

## Typical step costs
- Horizon 1650. The played success ended at 724 (1 ep): pitcher 305 (pick 118, carry 71, place and
  retract 116), drive back 70, cup 349 (pick 157, carry 64, place 128). Plan ~750.
