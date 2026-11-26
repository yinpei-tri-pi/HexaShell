# PickPlaceCounterToSink

## Judging
- Done when the object lies in the sink's basin - its middle well inside, not on the rim or a
  drainboard - the fingers open and the hand well away. It fired in the retract after the release
  (2 eps). Another object already in the basin does not matter.
- Still running: still held, on the rim or the drainboard, or the hand still in the basin.

## Flow
1. Priors: the base starts facing the sink; the object lies at the counter's front edge beside
   the sink, 0.5-0.7 m to the left or right of the base (2 eps). Its name may find nothing
   ('eggplant' NOT FOUND, 1 ep): zoom on it and point, `robot.measure(('left', (x, y)))`.
2. Drive sideways toward it, leaving it ~0.1 m to that side: `robot.drive(left=0.58)` and
   `left=-0.40` (30-39 steps, 2 eps). No drive back: from there the arm carried it 0.3 m sideways
   into the basin (2 eps).
3. System1 for the rest, all first tries (2 eps): reach, grasp, lift, `carry the X to the sink`,
   `lower the X into the sink`, release, `retract the arm from the sink`. The carry already took
   the eggplant low into the basin: the release came next (1 ep).
4. Before the release, look: the object over the deep basin, clear of the rim (and of a ribbed
   drainboard beside it, 1 ep), held low.

## Verified parameters
- Holds: eggplant 4.7 cm, dish brush handle 1.8 cm, unchanged to the release (2 eps). Let go with
  the grasp point ~0.78 m up, ~15 cm under the counter top (2 eps).

## Common failures and fixes
- None in the pilot. Dropped on the rim or the counter: pick it up again by hand from there and
  set it over the basin's middle (untested).

## Typical step costs
- Horizon 600. Successes 260 and 287 (2 eps): drive 30-39, reach 38-59, grasp 40-43, lift 24-25,
  carry 42-69, lower 41 (1 ep), release 31-42, retract 9-15.
