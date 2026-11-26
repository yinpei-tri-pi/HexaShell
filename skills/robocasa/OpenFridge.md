# OpenFridge

## Judging
- Done when the fridge compartment's door is swung wide open, about square to the front or more;
  "Open the fridge doors." = two doors side by side: both. The episode ends during the last pull; the
  hand may still hold the handle. Still running: a door only part open.
- Freezer doors and drawers do not count: side by side, the narrower left door (ice dispenser) is the
  freezer, the right one the fridge (1 ep); with a bottom freezer it is the upper door (1 ep).

## Flow
1. The base starts in front of the fridge, the handle ~0.55-0.6 m ahead (2 eps). Name the door in the
   reach: `reach to the right fridge door handle` (side by side) or `reach to the fridge door handle`.
2. System1 reach (59-71 steps), grasp (24-32; held 3.1-4.5 cm), pull (100-139, success during it)
   (2 eps). Check the grasp before the pull: the bar between the pads, `holding`.
3. A pair: after the first door, let go and back the hand straight out before the next reach; a
   drive with the arm out dragged the hand into an open door (CloseFridge, 1 ep). Then the other.
4. By hand, only if the pull slips twice (untested here): close on the handle and turn the base about
   the hinge, `robot.drive(turn=..., about=hinge)` as section 5 says (hinge at the door's outer
   edge, away from the handle; `dry_run=True` first).

## Common failures and fixes
- None in the pilot.

## Typical step costs
- Horizon 900; one door done at 191-234 (2 eps); a pair, plan about twice that.
