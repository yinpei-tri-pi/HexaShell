# CloseDrawer

## Judging
- Done when the named drawer is pushed right in, its front flush with the fronts beside it; the
  episode ends during the push, no hand-away needed.
- "left drawer" / "right drawer" = the top drawer under the counter on that side of the base, the
  only one standing out (pulled part of the way); the base starts beside it (2 eps: right).
- Still running: the push stopped short, or it pushed the counter edge or another drawer.

## Flow
1. No drive: System1 reached the drawer front from the start pose (78-90 steps, worded `reach to the
   right drawer front`) and pushed it shut (23-31) (2 eps).
2. Before the push, the wrist picture should show this drawer's front close ahead of the fingers.
3. By hand, only if a `continue to` still leaves a gap (untested): `robot.to_world` on the drawer
   front beside its handle bar (side camera) = f. Closed gripper, pitch 0, yaw 0, roll 0, to
   (f[0] - 0.08, f[1], f[2]); then `robot.goto(by=(0.10, 0, 0))` legs until BLOCKED, a look after
   each: the front moves straight in along +x. Push the front's face beside the bar, not the bar.

## Common failures and fixes
- None in the pilot.
- No `robot.home()` with the hand at the front (OpenDrawer: 95-143 steps or BLOCKED).

## Typical step costs
- Horizon 450; done at 109-113 (2 eps). Room for several by-hand pushes.
