# CheesyBread
## Judging
- Done when the wedge of cheese lies on the slice of bread, touching the bread itself (not only the
  cutting board beside it), the bread still on its board, let go, and the hand well away from the
  cheese; it fired on the retract (2 eps).
- Pushing the bread or the board while placing can spoil it: the bread must stay on the board.
## Flow
1. Priors: the wedge on the counter ~0.23-0.29 m ahead, ~0.2 m to one side; the bread slice on a
   cutting board beside it, ~0.3-0.45 m ahead, nearer the base's line (2 eps). No drive was needed.
2. System1 did every step at once (2 eps): reach (from above, pitch 84-87), grasp, lift ~10 cm,
   carry over the slice, lower, release, retract.
3. Look after the carry and after the lower: the wedge over the middle of the slice, with bread
   showing on both sides of it in the wrist picture (2 eps), not over the bare board.
4. By hand, if System1 fails (untested here): from above with `yaw=thing.grip_yaw` across the
   wedge's narrow side, the grasp point about half its height, `robot.gripper('close')` (a wedge:
   not 'light'); lift 10 cm; over the slice's middle; lower till the cheese is ~1 cm above the
   bread; open; `robot.goto(by=(0, 0, 0.15))`, then away.
## Verified parameters
- Held at 4.2 and 2.1 cm (two wedges), the width steady to the release (2 eps). Released with the
  grasp point at ~1.04 m, 2-6 cm below where the carry left it (2 eps).
## Common failures and fixes
- None in the pilot. Released high over the slice's edge, a wedge can tip onto the board: release
  low, over the middle.
## Typical step costs
- Horizon 750. 315-370 steps (2 eps): reach 79-89, grasp 31-51, lift 38-39, carry 45, lower 48-57,
  release 34-45, retract 40-44.
