# OpenOven

## Judging
- Done when the door is pulled right down, lying open nearly flat; part way does not count. The
  episode ends during the pull; the hand may still hold the bar.
- A wall oven (under a microwave, 1 ep) or one under a cooktop; door hinged at its bottom, a
  horizontal bar across its top. The base starts beside it (the oven on the left, 2 eps). A microwave
  above has its own door and handle: not it.

## Flow
1. Horizon 300: no surveys. `robot.to_world` on the bar's two ends (side camera) for its middle
   (x_h, y_m); `robot.drive(to=(x_h - 0.53, y_m), heading=0)` (38-40 steps; the base 0.52-0.54 m
   behind the bar, 2 eps).
2. System1 reach (91-110 steps; it ends at roll ~90, fingers above and below the bar), grasp (32-40;
   held 2.9-3.3 cm), pull (29-37, success during it) (2 eps).
3. Grasp missed twice (untested): `robot.measure` the bar by pointing; open, pitch 0, yaw 0, roll 90
   (System1's pose), 6 cm short of its middle, onto it, `robot.gripper('close')`.
4. Pull failed twice (untested): the bar held, `robot.arc(hinge, -30, axis='y')` legs, hinge = the
   door's bottom edge at the front (- brings the top toward the base; `dry_run=True` first: the end
   must be lower and nearer the base).

## Common failures and fixes
- None in the pilot. Both drove first; System1's reach from the drive took ~100 steps, a third of
  the budget: give it no extra reach or `continue to` unless the wrist picture shows it short.

## Typical step costs
- Horizon 300; done at 206-211 (2 eps): drive ~40, reach ~100, grasp ~35, pull ~35.
