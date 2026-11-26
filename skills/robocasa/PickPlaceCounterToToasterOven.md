# PickPlaceCounterToToasterOven

## Judging
- Done when the bread rests on the rack (or tray) the instruction names, the fingers open and the
  hand well away. It fired in the retract after the release (2 eps). The door and the rack start
  open and pulled out; leave them so (closing is not asked).
- "top"/"bottom": the named level is the one already pulled out over the open door. On the door,
  the other level, the plate or the counter, it fails.

## Flow
1. Priors: the base faces the toaster oven, its door down and the rack out over it; the bread
   sits on a plate at the counter's front edge ~0.5 m to the side (right in 2 eps; it may be
   left).
2. One sideways drive about halfway toward the plate, so that the arm reaches both the plate and
   the rack: `robot.drive(left=-0.28)` and `left=-0.33`, plate 0.48-0.53 m to the side (24-27
   steps, 2 eps). No other drive.
3. System1 for the rest, all first tries (2 eps): reach, grasp, lift, `carry the bread to the rack
   of the toaster oven` ("top rack" when the instruction says so), `lower the bread onto the rack
   of the toaster oven`, release, `retract the arm from the toaster oven`.
4. Before the release, look: the bread over the rack's bars and inside the oven's front, held low
   (grasp point ~3 cm over the bars, 1 ep), not over the door.

## Verified parameters
- Holds: 6.5 cm and 7.4 cm on the bread, unchanged to the release (2 eps).

## Common failures and fixes
- None in the pilot. A rack pushed in by the hand: pull it out again before placing (untested;
  `pull the toaster oven rack out`).

## Typical step costs
- Horizon 450. Successes 262 and 297 (2 eps): drive 24-27, reach 57-59, grasp 29-37, lift 27-31,
  carry 39-56, lower 39-40, release 28-39, retract 12-15.
