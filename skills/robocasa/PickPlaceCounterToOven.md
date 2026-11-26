# PickPlaceCounterToOven

## Judging
- Done when the food rests inside the tray on the oven's pulled-out rack, away from its rim, the
  fingers open and the hand well away; it fired in the retract after the release (23 eps).
- "top"/"bottom rack": the one already slid out with the tray on it. Food on the bare rack in
  front of the tray fails (1 ep).

## Flow
1. Where the oven is, from the start pictures (no steps):
   - beside the start counter, 0.5-0.8 m to a side, or about 2 m ahead to a side: no drive;
     System1 does every step of its table (20 of 21 succeeded, 290-460 steps);
   - not in them: it stood 1.5-1.7 m to the LEFT, past a tall refrigerator (9 eps). System1's
     carry stopped at the refrigerator's front in 8 of 9; 6 of 9 failed, 2 of them with the
     food already in the tray when the steps ran out.
2. Far oven: give System1 the carry once. Stopped with the fridge ahead and no tray below: no
   `continue to`. `robot.drive(forward=-0.25, turn=85)` (40 steps) shows the oven; measure the
   tray's centre T; `robot.drive(to=(T[0] - 0.58, T[1] - 0.05), heading=0)` (60-90 steps): the
   base square to the oven, as at the start (4 eps). Then carry by hand, the hand's angles kept,
   to 10-15 cm over the tray's middle; then System1 lower, release, retract. Searching right
   first, turning beside the counter: BLOCKED, 200-290 steps lost (2 eps).
3. The lower can stop high or at the tray's near rim: one `continue to`, then lower by hand,
   the hand's angles kept. At a joint limit or BLOCKED with the food over the rim: drive the
   base 8-12 cm toward the tray's middle and lower again (2 eps); released over the rim, it fell
   on the bare rack (1 ep). Over the middle, grasp point 3-9 cm above the floor: release (5 eps).

## Common failures and fixes
- The food slipped during a carry next to the fridge and was lost (1 ep): carry it held close,
  check the gap before each drive.

## Typical step costs
- Horizon 600. Near oven: 290-460 (20 eps). Far oven: successes 477-600 (3 eps); the drives
  and the carry by hand cost 200-270, so start them by step ~250.
