# OpenDishwasher

## Judging
- Done when the door is pulled right down, lying open nearly flat in front; part way does not count.
  The episode ends during the pull; the hand may still hold the bar. Racks do not matter.
- It starts shut under the counter, beside the base (on the right, 2 eps), a long horizontal bar near
  its top. Drawer bars nearby are not it: `robot.measure('dishwasher door handle')` also reported a
  second one ~0.6 m away (1 ep).

## Flow
1. `robot.to_world` on the bar's two ends (side camera) for its middle (x_h, y_m): 0.50-0.54 m long,
   x 0.25-0.30 (2 eps). `robot.drive(to=(x_h - 0.43, y_m), heading=0)`: square in front (1 ep, 39
   steps); 0.36 m to the side of the middle also worked (1 ep).
2. System1 reach (86-90 steps), grasp (30-38; held 3.1-4.2 cm, roll ~90), pull (2 eps).
3. The pull: one ran out of System1's budget with the door part down, the bar held; a `continue to`
   finished it (9 steps). One let go of the bar with the door still shut (37 steps): re-grasped by
   hand at the measured middle, `robot.goto((h.center[0] + 0.006, h.center[1], h.center[2]), pitch=5,
   yaw=0, roll=90, grip='open')` (29 steps), `robot.gripper('close')` (3.7 cm), then System1
   `pull the dishwasher door open again` opened it (64 steps) (1 ep).
4. By hand, only if the pull fails twice (untested): the bar held, `robot.arc(hinge, -30, axis='y')`
   legs, hinge = the door's bottom edge at the front (- lowers a door that opens toward the base;
   `dry_run=True` first: the end must be lower and nearer the base); re-grip when the hand lags.

## Common failures and fixes
- System1's grasp closed ~2 cm short of the bar's measured middle in x and its pull let go (1 ep);
  the other closed on it and held. Compare `state().at` with the measured bar: 2 cm or more short,
  re-grasp at the middle before the pull.

## Typical step costs
- Horizon 450. Done at 276-277 (2 eps): drive 21-39, reach ~90, grasp ~35, pull 37-100, plus a
  `continue to` (9) or a re-grasp and pull (~105).
