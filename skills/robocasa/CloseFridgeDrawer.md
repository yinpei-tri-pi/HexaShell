# CloseFridgeDrawer

## Judging
- Done when the fridge drawer that starts pulled out (a clear bin low in the fridge compartment,
  behind the open doors) is pushed right in; most of the way is not enough. The episode ends during
  the push; no hand-away needed. The doors stay open: leave them.
- A freezer drawer below the doors does not count; do not touch it.

## Flow
1. The base starts facing the fridge, the doors wide open. No drive: System1 reached the drawer front
   from the start pose (58-108 steps; worded `reach to the fridge drawer front` or `... handle`) and
   pushed it shut (36-55) (2 eps).
2. After the reach: the hand at the drawer's front wall, low in the fridge, not on a shelf above it or
   a door bin (the wrist picture).
3. By hand, only if a `continue to` still leaves a gap (untested): `robot.to_world` on the top of the
   front wall = f. Closed gripper, pitch 45, yaw 0, roll 0, to (f[0] - 0.05, f[1], f[2] - 0.03);
   then `robot.goto(by=(0.08, 0, 0))` legs until BLOCKED, a look after each. Stay under the shelf
   above; push the front's face, not its top edge.

## Common failures and fixes
- None in the pilot. The reach is the step to check: System1 pushed from wherever it ended.

## Typical step costs
- Horizon 450; done at 113-144 (2 eps).
