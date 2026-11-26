# AlignSilverware

## Judging
- Done when the fork lies on the dining counter on the plate's left and the spoon on its right, each
  close beside the rim and beside the plate's middle (not toward its front or back edge, not on the
  rim), and the hand has moved well away from the plate.
- Left and right are the diner's: standing on the stool side facing the plate, the fork goes on the
  robot's left (+y of the base), the spoon on its right (2 eps). From across the counter they swap.
- Still running: a utensil rests on the rim or sits off toward the plate's near or far edge; the
  hand is still over the plate.

## Flow
1. Priors (2 eps): the fork lies on the counter 0.3-0.35 m ahead of the start pose, the spoon
   0.2-0.3 m to its right. The plate (~23 cm across) is on the dining counter by a stool, on the far
   (stool) side of an island ~3 m away, behind or beside the start.
2. Fork: System1 reach, grasp, lift (2 of 2 at once).
3. Find the plate yourself: System1's `search for the plate` drove along the wall counter and back
   (2 eps, 100-120 steps each). Drive into the open aisle first (a turn next to the counter was
   BLOCKED, 1 ep), turn the base 90-120 degrees at a time and look; `robot.measure` the plate and
   `robot.to_world` on the island's corners (2 eps).
4. Plan one route round the island's short end, legs of `robot.drive(to=(x, y), heading=h)` keeping
   ~0.5 m from its corners, and reuse it for all three trips (2 eps, no leg BLOCKED).
5. Stand on the stool side, square to the counter, behind the stools, the plate's centre 0.45-0.7 m
   ahead. Put the place spot straight ahead: for the fork the plate's centre 0.1-0.2 m to the base's
   right, for the spoon ~0.15 m to its left (2 eps).
6. System1 `carry`, `lower`, `release`, `retract` the fork (2 of 2 each). Before the release, look:
   the fork must be over bare counter beside the rim.
7. Spoon: back by the same legs, then System1 reach, grasp, lift. Its grasp closed fully twice in
   1 ep: open, move the open hand over the spoon's bowl (pitch ~87, yaw 0), down to ~1.5 cm above
   the counter, close: held 1.4 cm (1 ep). Held by the bowl, its handle sticks out: its middle ended
   23 cm out from the plate's centre; a 7 cm move in before the release fixed it (1 ep).
8. Spoon: carry, lower, release by System1; `retract the arm from the plate` ended both episodes.

## Verified parameters
- Holds: fork 0.9-1.1 cm, spoon 1.1-1.4 cm; none slipped in drives of up to four legs (2 eps).
- Released with the grasp point 16-20 cm to the side of the plate's centre and 0-8 cm from it front
  to back: counted (2 eps).
- Trips round the island: 290-510 steps each (6 trips, 2 eps).

## Common failures and fixes
- Finding the plate cost 170-280 steps with System1's tries (2 eps): skip them; one look round from
  the aisle with two or three large turns, then measure.
- The route decides the cost: 290-320 steps a trip in one kitchen, 465-510 in the other (2 eps).
  Drive the whole route in one cell, checking `.reached` and `holding` after each leg.
- No time for detours: one episode ended with 159 steps left (1 ep).

## Typical step costs
- Horizon 2550. Successes 1949 and 2391 (2 eps): a pick 150-270, a placing 150-220, finding the plate
  170-280, three trips 900-1450. After the fork's retract the spoon's half took 1070-1250 (2 eps).
- Plan ~2000: find 150, trips 3 x 330, picks 2 x 180, placings 2 x 200.
