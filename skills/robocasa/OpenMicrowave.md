# OpenMicrowave

## Judging
- Done when the door is swung wide open, about square to the front or more; ajar does not count. The
  episode ends during the pull; the hand may still hold the handle. Press no buttons.
- Hinged on its LEFT; the handle is an upright bar on its right edge, just left of the keypad (2 eps).

## Flow
1. No drive: the base starts in front, the handle 0.33-0.4 m ahead and 1.36-1.58 m up (2 eps).
2. System1 reach (74-78 steps), grasp (32-33; held 2.9-3.8 cm), pull (142-184, success during it)
   (2 eps). Check `holding` before the pull; let the pull run to its end, then look.
3. Grip lost with the door still shut (untested here): `robot.measure` the bar by pointing; open,
   pitch 0, yaw 0, roll 0, 8 cm in front of its middle, onto it, `robot.gripper('close')`; then
   `robot.arc(hinge, -25, axis='z')` steps (- opens a left-hinged door; `dry_run=True` first: the end
   must be nearer the base and to the left), re-gripping when the hand lags. Hinge = `robot.to_world`
   on the door's left edge, a few cm behind its front.
4. Door part open, the hand off it (untested here): push its INNER face, as in OpenCabinet step 4:
   closed hand inside the door near its free edge, yaw along the door toward the hinge, touching it;
   `robot.arc(hinge, -40, axis='z')`, then more until BLOCKED at its stop.

## Common failures and fixes
- None in the pilot.

## Typical step costs
- Horizon 600; done at 248-295 (2 eps); the pull is the longest step (142-184).
